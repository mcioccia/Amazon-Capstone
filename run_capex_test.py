"""AI-assisted coursework. Educational purposes only; not investment advice.

Reproduce the one-input capex experiment after the public prediction commit.
Run from a Git clone. Existing experiment output is never overwritten.
"""
from __future__ import annotations

import argparse
import copy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import allocation
import monitor

ROOT = Path(__file__).resolve().parent
PREDICTION_COMMIT = "213c92e80136565b0fe0437adb4261401ab47ba1"
PREDICTION_SHA256 = "66b2235b3d16f68cd3df55fb82d137b162d1d98307cc3ec05c9f249ef7a1b2b1"
REPO = "https://github.com/mcioccia/Amazon-Capstone"
NOTICE = "OpenAI Codex assisted with this experiment and comparison. Matt owns the decision. Educational purposes only; not financial or investment advice."


def now():
    return datetime.now(timezone.utc).isoformat()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def compact_checks(result):
    checks = result["company"]["checks"]
    residuals = [abs(c["residual"]) for c in checks if isinstance(c["residual"], (int, float))]
    floor = result["company"]["assumptions"]["cash_floor"]
    years = result["company"]["years"]
    return {
        "valid": result["company"]["valid"],
        "passed": sum(bool(c["passed"]) for c in checks),
        "total": len(checks),
        "failed": [c["name"] for c in checks if not c["passed"]],
        "maximum_absolute_residual_usdm": max(residuals, default=0),
        "cash_floor_usdm": floor,
        "cash_floor_pass": all(y["balance_sheet"]["cash"] >= floor - 0.01 for y in years),
        "lowest_year_end_cash_usdm": min(y["balance_sheet"]["cash"] for y in years),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="outputs/capex-210bn-2026-12-06")
    args = parser.parse_args()
    dest = (ROOT / args.output_dir).resolve()
    if not dest.is_relative_to(ROOT / "outputs"):
        raise ValueError("Keep experiment records inside the project's outputs folder.")
    if dest.exists():
        raise FileExistsError("Preserving the original run. Choose a new --output-dir for a reproduction.")

    print(NOTICE, flush=True)
    prediction = git("show", PREDICTION_COMMIT + ":docs/locked-changed-input.md")
    if hashlib.sha256(prediction).hexdigest() != PREDICTION_SHA256:
        raise ValueError("The pre-run prediction does not match its verified public snapshot.")
    commit_time = git("show", "-s", "--format=%cI", PREDICTION_COMMIT).decode().strip()
    started = now()
    if datetime.fromisoformat(commit_time) >= datetime.fromisoformat(started):
        raise ValueError("Prediction must precede the experiment.")
    source_files = ["monitor.py", "corporate.py", "allocation.py", "portfolio.py", "ai_review.py"]
    source_files += [str(p.relative_to(ROOT)).replace("\\", "/") for p in sorted((ROOT / "data").glob("*")) if p.is_file()]
    source_files += ["outputs/ai-review-completed-2026-12-02.json", "outputs/base-result.json"]
    hashes = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in source_files}
    code_matches_lock = {name: git("show", PREDICTION_COMMIT + ":" + name) == (ROOT / name).read_bytes() for name in source_files}
    if not all(code_matches_lock.values()):
        raise ValueError("Inputs or engine differ from the locked baseline; review before reproducing this experiment.")

    dest.mkdir(parents=True)
    (dest / "prediction-before.md").write_bytes(prediction)
    metadata = {
        "disclosure": NOTICE,
        "authorship": "AI-assisted prediction; chronology does not establish AI-off authorship.",
        "prediction_commit": PREDICTION_COMMIT,
        "prediction_commit_url": REPO + "/commit/" + PREDICTION_COMMIT,
        "prediction_commit_time": commit_time,
        "prediction_sha256": PREDICTION_SHA256,
        "started_utc": started,
        "python": sys.version,
        "command": "python run_capex_test.py --output-dir " + args.output_dir,
        "source_sha256": hashes,
        "source_bytes_match_prediction_commit": code_matches_lock,
        "new_ai_calls": 0,
        "review_handling": "Same archived completed review; unchanged guards applied separately to each input packet.",
    }
    write_json(dest / "run-metadata.json", metadata)
    review = json.loads((ROOT / "outputs/ai-review-completed-2026-12-02.json").read_text(encoding="utf-8"))
    base_inputs = copy.deepcopy(monitor.BASE)
    settings = copy.deepcopy(allocation.BASE)
    changed_inputs = copy.deepcopy(base_inputs)
    changed_inputs["capex_2026"] = 210000.0
    assert [k for k in base_inputs if base_inputs[k] != changed_inputs[k]] == ["capex_2026"]

    results = {}
    times = {}
    for name, inputs in (("before", base_inputs), ("after", changed_inputs), ("restored-base", base_inputs)):
        print("Running " + name, flush=True)
        times[name] = {"started_utc": now()}
        result = monitor.run(copy.deepcopy(inputs), copy.deepcopy(settings), copy.deepcopy(review))
        times[name]["finished_utc"] = now()
        results[name] = result
        write_json(dest / (name + ".json"), result)

    before, after, restored = (results[n] for n in ("before", "after", "restored-base"))
    old = json.loads((ROOT / "outputs/base-result.json").read_text(encoding="utf-8"))
    invariants = {
        "base_financials_match_saved_output": before["company"] == old["company"] and before["portfolio"] == old["portfolio"],
        "restored_base_matches_before_exactly": restored == before,
        "portfolio_settings_unchanged": before["portfolio_settings"] == after["portfolio_settings"],
        "portfolio_results_unchanged": before["portfolio"] == after["portfolio"],
        "only_capex_input_changed": before["company_inputs"] | {"capex_2026": 210000.0} == after["company_inputs"],
        "base_ai_review_accepted": not before["ai_guard_errors"],
        "changed_inputs_reject_stale_review": bool(after["ai_guard_errors"]),
        "base_restores_ai_acceptance": not restored["ai_guard_errors"],
        "source_files_unchanged": all(hashlib.sha256((ROOT / n).read_bytes()).hexdigest() == h for n, h in hashes.items()),
        "module_defaults_unchanged": monitor.BASE == base_inputs and allocation.BASE == settings,
    }
    checks = {name: compact_checks(result) for name, result in results.items()}
    b, a = before["company_metrics"], after["company_metrics"]
    metrics = ["operating_cash_flow", "cash_capex", "cash_after_capex", "cash_coverage", "fcff", "additional_borrowing", "final_year_fcff"]
    comparison = {
        "disclosure": NOTICE,
        "units": "USD millions except cash_coverage in times; signed changes are after minus before.",
        "company": {key: {"before": b[key], "after": a[key], "change": a[key] - b[key]} for key in metrics},
        "prediction": {"central_coverage": .77, "coverage_range": [.77, .81], "rough_arithmetic_in_explanation": .79,
                       "direction_match": a["cash_coverage"] < b["cash_coverage"],
                       "inside_predicted_range": .77 <= a["cash_coverage"] <= .81,
                       "actual_minus_central_times": a["cash_coverage"] - .77,
                       "borrowing_years": [y["year"] for y in after["company"]["years"] if y["borrowing"] > .01]},
        "invariants": invariants,
        "checks": checks,
        "ai_guard_errors": {name: r["ai_guard_errors"] for name, r in results.items()},
        "gate": {name: r["gate"] for name, r in results.items()},
        "actions": {name: {"investment_action": r["investment_action"], "system_decision": r["system_decision"]} for name, r in results.items()},
    }
    metadata.update(finished_utc=now(), runs=times, success=all(invariants.values()) and all(c["valid"] and c["cash_floor_pass"] for c in checks.values()))
    write_json(dest / "comparison.json", comparison)
    write_json(dest / "run-metadata.json", metadata)
    print(json.dumps(comparison, indent=2), flush=True)
    if not metadata["success"]:
        raise AssertionError("Experiment verification failed; inspect retained results before interpreting them.")
    print("PASS: linked accounting, cash floors, input isolation, AI guards, and exact base restoration.", flush=True)


if __name__ == "__main__":
    main()
