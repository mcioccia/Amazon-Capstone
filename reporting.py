"""OpenAI Codex assisted. Educational purposes only; not investment advice.

Current evidence status and read-only access to the frozen capex experiment.
The original engines, prediction, outputs and hashes remain unchanged.
"""
from __future__ import annotations
import copy
from datetime import datetime
import hashlib
import json
from pathlib import Path
import ai_review
import monitor

ROOT = Path(__file__).resolve().parent
REPO = "https://github.com/mcioccia/Amazon-Capstone"
EXPERIMENT = Path("outputs/capex-210bn-2026-12-06")
REVIEW = Path("outputs/ai-review-completed-2026-12-02.json")
PREDICTION_COMMIT = "213c92e80136565b0fe0437adb4261401ab47ba1"
RESULT_COMMIT = "334b5c8a75672aa7adeb9d79654010b1232c9d85"
NOTICE = "OpenAI Codex assisted; Matt owns the analysis and decision. Educational purposes only; not financial or investment advice."
ARCHIVE_HASHES = {
    "after.json": "d7d71043155e44b6b49fb4f1fca344c7f8c34b026f3ae9c741b63d2501063157",
    "before.json": "c9a64278c28849d110bde7c00f6a9ac154645ad3785bbcbf56f0b0f143dbaa34",
    "comparison.json": "120bc08ece19cccc26f6d0c4e7c4f7b4d214986013a54e5bff1007e21747984d",
    "comparison.md": "e16265b51e281beee971382090fcc5705bd60022f9918cf549e4509717aa02e8",
    "console.txt": "65bd111c3000978b03c0e4368969175dd8a4805f3281f59cf6272022a667ca5c",
    "prediction-before.md": "66b2235b3d16f68cd3df55fb82d137b162d1d98307cc3ec05c9f249ef7a1b2b1",
    "restored-base.json": "c9a64278c28849d110bde7c00f6a9ac154645ad3785bbcbf56f0b0f143dbaa34",
    "run-metadata.json": "0809bb46b6be21f702a56c6e9679e1c51b3c2d357fb34f81dbb880f971525528",
}


def load_completed_review(root=ROOT):
    """Read the actual saved human-reviewed response, never a substitute fixture."""
    value = json.loads((Path(root) / REVIEW).read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError("The saved AI review must be an object.")
    return value


def load_experiment(root=ROOT):
    """Fail closed on missing/altered evidence; no model runs or file writes."""
    folder = Path(root) / EXPERIMENT
    files = {}
    for name, expected in ARCHIVE_HASHES.items():
        raw = (folder / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError("Saved experiment integrity failed: " + name)
        if name.endswith(".json"):
            files[name[:-5]] = json.loads(raw)
    before, after, restored = (files[key] for key in ("before", "after", "restored-base"))
    comparison, metadata = files["comparison"], files["run-metadata"]
    if not metadata["success"] or not all(comparison["invariants"].values()):
        raise ValueError("Saved experiment has failing invariants.")
    if datetime.fromisoformat(metadata["prediction_commit_time"]) >= datetime.fromisoformat(metadata["started_utc"]):
        raise ValueError("The prediction did not precede the saved run.")
    if before != restored or before["portfolio"] != after["portfolio"]:
        raise ValueError("Saved input isolation or restoration did not hold.")
    for result in (before, after, restored):
        if not result["company"]["valid"] or not all(c["passed"] for c in result["company"]["checks"]):
            raise ValueError("The archived result fails an accounting check.")
    return files


def current_presentation(result, root=ROOT):
    """Replace outdated administrative labels only; never change math or gates.

    Completion means an actual evidence file is present, not that an outcome
    is favorable or a grader/committee has approved it.
    """
    result = copy.deepcopy(result)
    root = Path(root)
    result["engine_administrative_labels"] = result["system_blockers"]
    records = [
        ("Paper-pilot policy", "Recorded · Dec 3", "docs/decision-memo.md"),
        ("Revised mandate", "Approved · Dec 10", "docs/mandate.md"),
        ("Return uncertainty analysis", "Executed · Dec 10", "docs/uncertainty-analysis.md"),
        ("Student source check", "Recorded · Dec 3", "docs/independent-source-check.md"),
        ("Purdue review and challenge", "Recorded · Dec 2", str(REVIEW)),
        ("Prediction and completed experiment", "Recorded · Dec 6", "docs/locked-changed-input.md"),
        ("Final-prediction authorship", "Matt's clarification recorded", "docs/prediction-authorship-clarification.md"),
    ]
    evidence = [{"Evidence": name, "Status": label if (root/path).is_file() else "Missing",
                 "File": path} for name, label, path in records]
    evidence += [
        {"Evidence": "Fresh Capstone partner cold run", "Status": "Pending", "File": "docs/validation-and-ai-use.md"},
        {"Evidence": "Final videos, captions and access checks", "Status": "Pending", "File": "docs/manifest.md"},
    ]
    blockers = [
        "Historical scope approved for paper testing only; refresh and align source dates before real funding.",
        "Complete a fresh Capstone partner cold run and review any failures.",
        "Complete final videos, corrected transcripts and submission access checks.",
    ]
    for item in evidence:
        if item["Status"] == "Missing":
            blockers.append("Missing evidence: " + item["Evidence"] + ".")
    try:
        load_experiment(root)
    except (OSError, ValueError, KeyError) as exc:
        blockers.append("Repair the saved experiment evidence: " + str(exc))
    if result["ai_guard_errors"]:
        blockers.append("The selected scenario needs a valid AI review bound to its exact inputs; the saved base review cannot clear changed inputs.")
    else:
        blockers.append("Bring the accepted AI assessment and its limitations to committee; passing the review guards does not authorize funding.")
    result["system_blockers"] = blockers
    result["evidence_register"] = evidence
    result["presentation_updated"] = "2026-12-10"
    result["presentation_scope"] = "Administrative status updated from documented evidence; original financial outputs and gate preserved."
    return result


def selected_case(result, archive):
    """Classify by all independent inputs, not just the headline capex number."""
    for key, label in (("before", "Original $200bn base"), ("after", "Locked $210bn inputs")):
        saved = archive[key]
        if result["company_inputs"] == saved["company_inputs"] and result["portfolio_settings"] == saved["portfolio_settings"]:
            return label
    return "Custom live scenario"


def experiment_markdown(archive):
    c = archive["comparison"]
    lines = ["## Locked $210 billion experiment", "", "Saved December 6, 2026; the prediction commit preceded the run. This is the saved experiment, separate from the selected live scenario.", "",
             "| Measure | $200bn base | $210bn test | Signed change |", "| --- | ---: | ---: | ---: |"]
    for key, label in [("operating_cash_flow","2026 CFO ($bn)"),("cash_after_capex","2026 cash after capex ($bn)"),
                       ("cash_coverage","2026 coverage (x)"),("additional_borrowing","Five-year new borrowing ($bn)"),("final_year_fcff","2030 economic FCFF ($bn)")]:
        row = c["company"][key]
        scale = 1 if key == "cash_coverage" else 1000
        lines.append(f"| {label} | {row['before']/scale:.6f} | {row['after']/scale:.6f} | {row['change']/scale:+.6f} |")
    pred = c["prediction"]
    lines += ["", f"Matt predicted {pred['central_coverage']:.2f}x, with a judgment range of {pred['coverage_range'][0]:.2f}–{pred['coverage_range'][1]:.2f}x. Actual coverage is inside that range; the range is not a statistical confidence interval.",
              "", "Borrowing occurs in 2027 and restores the $25bn cash floor. Higher depreciation reduces modeled 2026 taxes by $0.175bn; that is a tax effect, not evidence of investment payoff.",
              "", "All 29 engine checks pass in each run; all ten experiment invariants pass. The exact base was restored. Portfolio weights and its PASS verdict are unchanged, while the combined gate still requires review and adds a borrowing reason.",
              "", "The saved base AI review is correctly rejected on changed inputs; no new AI review was obtained for the test.",
              "", f"[Prediction commit]({REPO}/commit/{PREDICTION_COMMIT}) · [Original comparison]({REPO}/blob/{RESULT_COMMIT}/{EXPERIMENT.as_posix()}/comparison.md) · [Authorship clarification]({REPO}/blob/main/docs/prediction-authorship-clarification.md)"]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    print(NOTICE)
    print(experiment_markdown(load_experiment()))
