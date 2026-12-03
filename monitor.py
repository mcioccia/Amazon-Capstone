"""OpenAI Codex assisted. Educational purposes only; not investment advice."""
from __future__ import annotations
import copy
import hashlib
import json
import math
from pathlib import Path

import ai_review
import allocation
import corporate

ROOT = Path(__file__).resolve().parent
NOTICE = "OpenAI Codex assisted with code and documentation; the analyst owns the analysis and decision. Education only; not investment advice."
BASE = {"capex_2026": 200000.0, "aws_growth": 0.24, "aws_predep_margin": 0.59}
MONITOR_DATE = "2026-10-30"


def verify_archive():
    allocation.verify_inputs()
    ledger = json.loads((ROOT / "data/reuse-ledger.json").read_text(encoding="utf-8"))
    for item in ledger["files"]:
        actual = hashlib.sha256((ROOT / item["file"]).read_bytes()).hexdigest()
        if actual != item["sha256"]:
            raise ValueError("Reused archive changed: " + item["file"])
    source = json.loads((ROOT / "reused/project1/inputs.json").read_text(encoding="utf-8"))
    if corporate.load() != source:
        raise ValueError("Amazon base data changed. Reconcile its provenance before using it.")


def summarize_company(result):
    years = result["years"]
    return {
        "unit": "USD millions, except coverage (times)",
        "valid": result["valid"],
        "first_year": years[0]["year"],
        "cash_capex": years[0]["capex"],
        "operating_cash_flow": years[0]["cfo"],
        "cash_after_capex": years[0]["cfo"] - years[0]["capex"],
        "cash_coverage": years[0]["cfo"] / years[0]["capex"],
        "fcff": years[0]["fcff"],
        "additional_borrowing": sum(y["borrowing"] for y in years),
        "negative_cash_after_capex_years": [y["year"] for y in years if y["cfo"] < y["capex"]],
        "final_year_fcff": years[-1]["fcff"],
        "assumptions": {k: result["assumptions"][k] for k in BASE},
    }


def release_gate(company, portfolio, ai_assessment):
    """Material integration: a financial pass alone cannot release new allocation.

    Coverage below one or modeled new borrowing requires committee review.
    This is a proposed review policy, not a claim that Amazon is insolvent.
    """
    reasons = []
    rules = []
    chosen = portfolio.get("results", {}).get("Constrained")
    growth_share = sum(chosen.get("weights",{}).get(t,0) for t in ("QQQ","ONEQ","VUG")) if chosen else 0
    monitored = growth_share > 1e-12
    def rule(name, passed, observed, boundary, reason, applicable=True):
        rules.append({"check": name, "status": "NOT APPLICABLE" if not applicable else ("PASS" if passed else "REVIEW"), "observed": observed, "boundary": boundary})
        if applicable and not passed:
            reasons.append(reason)
    rule("Shared units",company.get("unit") == "USD millions, except coverage (times)",company.get("unit"),"USD millions; coverage in times","Shared corporate input has an unknown unit.")
    rule("Linked accounting",company["valid"],"Valid" if company["valid"] else "Invalid","Every accounting and funding check passes","Amazon accounting or funding checks fail.")
    coverage = company["cash_coverage"]
    borrowing = company["additional_borrowing"]
    if not all(math.isfinite(x) for x in (coverage, borrowing)):
        reasons.append("Non-finite shared corporate input.")
        rules.append({"check":"Finite corporate inputs","status":"BLOCKED","observed":"Invalid value","boundary":"Finite values required"})
    else:
        rule("Operating cash-flow coverage",coverage >= 1,f"{coverage:.3f}x"+("; informational only, no monitored equity sleeve" if not monitored else ""),"At least 1.000x when monitored equity is held","Forecast first-year operating cash flow does not cover cash capital spending.",applicable=monitored)
        rule("Additional borrowing",borrowing <= .01,f"USD {borrowing:,.3f} million"+("; informational only" if not monitored else ""),"No modeled new borrowing when monitored equity is held","Forecast requires additional borrowing to preserve its cash floor.",applicable=monitored)
    rule("Portfolio mandate",chosen is not None and chosen.get("verdict") == "PASS","No eligible mix" if chosen is None else chosen.get("verdict"),"Return, risk and reserve rules pass","No allocation passes the portfolio mandate.")
    rule("AI evidence challenge",ai_assessment == "no_additional_concern",(ai_assessment or "Pending or invalid")+("; Amazon escalation not applied without monitored equity" if not monitored else ""),"Valid review with no unresolved concern when monitored equity is held","Evidence review is pending or raises a concern requiring committee review.",applicable=monitored)
    return {"eligible_for_committee_review_only": not reasons,
            "new_allocation_status": "REVIEW REQUIRED" if reasons else "ELIGIBLE FOR COMMITTEE REVIEW",
            "reasons": reasons,"rules":rules,
            "monitored_equity_share":growth_share,
            "scope":"QQQ, ONEQ and VUG are a proposed growth-equity monitoring proxy, not measured Amazon exposure."}


def run(company_inputs=None, portfolio_settings=None, review=None, break_cash=False):
    verify_archive()
    settings = copy.deepcopy(allocation.BASE if portfolio_settings is None else portfolio_settings)
    if set(settings) != set(allocation.BASE):
        raise ValueError("Use exactly the disclosed portfolio controls.")
    company_inputs = copy.deepcopy(BASE if company_inputs is None else company_inputs)
    if set(company_inputs) != set(BASE):
        raise ValueError("Use exactly the three disclosed corporate controls.")
    for key, value in settings.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError("Invalid portfolio assumption: " + key)
    if not isinstance(settings["window"],int) or not isinstance(settings["lag"],int):
        raise ValueError("Estimation months and signal-lag days must be whole numbers.")
    company = corporate.calculate(company_inputs, break_cash=break_cash)
    metrics = summarize_company(company)
    portfolio = allocation.calculate(**settings)
    packet = ai_review.build_packet(metrics, settings)
    parsed, errors = ai_review.accepted_review(review, packet)
    assessment = None if errors else parsed["assessment"]
    gate = release_gate(metrics, portfolio, assessment)
    blockers = [
        "Review policy is a proposed design, not yet student-approved.",
        "Refresh or explicitly approve the historical corporate and market snapshots; they are not current.",
        "Complete a fresh locked prediction and independent capstone reproduction.",
    ]
    if errors:
        blockers.append("Complete or repair the real AI evidence review and human validation.")
    elif assessment != "no_additional_concern":
        blockers.append("Resolve or explicitly disposition the AI evidence concern with the committee.")
    if not company["valid"]:
        action="Stop allocation review: repair the corporate accounting or funding failure."
        gate["new_allocation_status"]="BLOCKED — INVALID CORPORATE MODEL"
    elif portfolio.get("results",{}).get("Constrained") is None:
        action="Defer allocation: no mix meets this mandate. Retain the objective and investigate the failure."
    elif gate["reasons"]:
        action="Pilot the monitoring workflow on paper; defer new money pending review."
    else:
        action="Bring the candidate to committee review; historical results do not authorize funding."
    return {
        "disclosure": NOTICE, "mode": "HISTORICAL REHEARSAL; NOT A CURRENT TRADE AUTHORIZATION",
        "monitor_snapshot": MONITOR_DATE, "corporate_information_cutoff": corporate.load()["information_cutoff"],
        "portfolio_price_end": portfolio.get("estimate_end"),
        "company_inputs": company_inputs, "portfolio_settings": settings,
        "company": company, "company_metrics": metrics, "portfolio": portfolio,
        "ai_packet": packet, "ai_guard_errors": errors, "gate": gate,
        "investment_action": action,
        "system_decision": "REVISE before decision use",
        "system_blockers": blockers,
    }


def write_output(result, target):
    Path(target).write_text(json.dumps(result, indent=2, allow_nan=False), encoding="utf-8")


if __name__ == "__main__":
    print(NOTICE)
    result = run()
    write_output(result, ROOT / "outputs/base-result.json")
    print(json.dumps({"company": result["company_metrics"], "portfolio": result["portfolio"]["results"],
                      "gate": result["gate"], "system_decision": result["system_decision"]}, indent=2))
