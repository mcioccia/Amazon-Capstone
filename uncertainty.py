"""I used OpenAI Codex for implementation. Education only; not investment advice.

Revised policy overlay; the original engines and locked experiment are unchanged.
Return uncertainty and future-path dispersion are different calculations.
"""
from __future__ import annotations

import copy
import csv
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path

import numpy as np
import allocation
import portfolio

ROOT = Path(__file__).resolve().parent
NOTICE = "I used OpenAI Codex to implement and test this analysis. I own the decision. Educational purposes only; not financial or investment advice."
POLICY_PATH = ROOT / "data/mandate-2026-12-10.json"


def policy():
    return json.loads(POLICY_PATH.read_text(encoding="utf-8"))


def nominal_target_pct(inflation_pct=None, real_pct=None):
    p = policy()
    inflation_pct = p["planning_inflation_pct"] if inflation_pct is None else inflation_pct
    real_pct = p["user_approved"]["real_growth_annual_pct"] if real_pct is None else real_pct
    if not all(math.isfinite(x) and x > -100 for x in (inflation_pct, real_pct)):
        raise ValueError("Inflation and real growth must be finite and above -100%.")
    return round(100 * ((1 + inflation_pct / 100) * (1 + real_pct / 100) - 1), 10)


def revised_settings():
    return copy.deepcopy(allocation.BASE) | {"target": nominal_target_pct()}


def read_returns(window):
    """Validate the full original panel, then retain synchronized monthly rows."""
    allocation.verify_inputs()
    allocation.estimates(window)  # Original parser validates all rows and dates.
    lines = [x for x in (ROOT / "data/prices.csv").read_text(encoding="utf-8-sig").splitlines()
             if x.strip() and not x.startswith("#")]
    rows = list(csv.reader(lines))
    prices = np.array([[float(x) for x in row[1:]] for row in rows[1:]])
    returns = prices[1:] / prices[:-1] - 1
    if not np.isfinite(returns).all() or (returns <= -1).any():
        raise ValueError("Invalid monthly returns; nothing is imputed.")
    return returns[-window:], [r[0] for r in rows[2:]][-window:]


def block_indices(n, length, replicates, block_months, seed):
    if min(n, length, replicates, block_months) < 1 or block_months > n:
        raise ValueError("Invalid bootstrap dimensions.")
    rng = np.random.default_rng(seed)
    starts = rng.integers(0, n, size=(replicates, math.ceil(length / block_months)))
    return ((starts[:, :, None] + np.arange(block_months)) % n).reshape(replicates, -1)[:, :length]


def simultaneous_lower_bounds(returns, block_months=3, confidence=.9, replicates=5000, seed=43900):
    """Approximate simultaneous bounds, not pointwise bounds selected after search.

    Resample joint monthly vectors in circular blocks. The 90th percentile of
    max standardized positive mean-estimation error supplies one common critical
    value. A weighted sum of asset lower bounds applies to every long-only mix
    on the event all six bounds hold. No exact finite-sample coverage is claimed.
    """
    r = np.asarray(returns, dtype=float)
    if r.ndim != 2 or len(r) < 12 or not np.isfinite(r).all() or (r <= -1).any():
        raise ValueError("Need finite joint returns above -100%, with at least 12 months.")
    if not .5 < confidence < 1 or replicates < 100:
        raise ValueError("Invalid confidence or too few resamples.")
    indices = block_indices(len(r), len(r), replicates, block_months, seed)
    means = 12 * r.mean(axis=0)
    resampled = 12 * r[indices].mean(axis=1)
    se = resampled.std(axis=0, ddof=1)
    active = se > 1e-12
    standardized = np.zeros_like(resampled)
    standardized[:, active] = (resampled[:, active] - means[active]) / se[active]
    critical = max(0.0, float(np.quantile(standardized.max(axis=1), confidence, method="linear")))
    lower = means - critical * se
    return {"means": means, "se": se, "lower": lower, "critical": critical,
            "replicates": replicates, "block_months": block_months, "confidence": confidence, "seed": seed}


@lru_cache(maxsize=24)
def context(window, block_months=3, confidence=.9):
    # Cache keyed by immutable source hashes as verified on every public call.
    values, dates = read_returns(window)
    spec = policy()["uncertainty_method"]
    bound = simultaneous_lower_bounds(values, block_months, confidence, spec["replicates"], spec["seed"])
    data = allocation.estimates(window)
    return values, dates, data, bound


def measure(weights, settings, data, bound, floor):
    ordered = [weights[f] for f in allocation.FUNDS]
    means = [s["return"] for s in data["sleeves"]]
    means[0] += settings["qqq_shift"] / 100
    lows = bound["lower"].copy()
    lows[0] += settings["qqq_shift"] / 100
    cov = portfolio.build_covariance_matrix([s["volatility"] for s in data["sleeves"]], data["correlations"])
    gross = portfolio.portfolio_return(ordered, means)
    risk = portfolio.portfolio_volatility(ordered, cov)
    turnover = portfolio.one_way_turnover(ordered, portfolio.equal_weights(len(ordered)))
    cost = turnover * settings["cost_bp"] / 10000
    net, lower = gross - cost, float(np.dot(ordered, lows)) - cost
    rules = []
    if net < settings["target"] / 100 - 1e-12:
        rules.append("Nominal net estimate below target")
    if risk > settings["vol_limit"] / 100 + 1e-12:
        rules.append("Annual volatility above limit")
    if weights["BIL"] < floor - 1e-12:
        rules.append("BIL below effective reserve minimum")
    nominal_rules = list(rules)
    if lower < settings["target"] / 100 - 1e-12:
        rules.append("Conservative net-return bound below target")
    return {"weights": dict(weights), "gross": gross, "net": net, "risk": risk, "reserve": weights["BIL"],
            "turnover": turnover, "cost": cost, "lower_net": lower, "haircut_pp": 100*(net-lower),
            "cushion_pp": 100*net-settings["target"], "conservative_cushion_pp": 100*lower-settings["target"],
            "nominal_verdict": "FAIL" if nominal_rules else "PASS", "verdict": "FAIL" if rules else "PASS",
            "rules": rules, "nominal_rules": nominal_rules}


def assess(settings=None, block_months=None, confidence=None):
    allocation.verify_inputs()
    settings = copy.deepcopy(revised_settings() if settings is None else settings)
    spec = policy()["uncertainty_method"]
    block_months = spec["block_months"] if block_months is None else block_months
    confidence = spec["confidence"] if confidence is None else confidence
    nominal = allocation.calculate(**settings)
    if nominal["signal"] is None:
        return {"settings": settings, "nominal": nominal, "selected": None, "feasible": 0,
                "comparisons": {}, "stop": nominal["stop"]}
    values, dates, data, bound = context(settings["window"], block_months, confidence)
    lower_sleeves = [dict(s) for s in data["sleeves"]]
    for i, sleeve in enumerate(lower_sleeves):
        sleeve["return"] = float(bound["lower"][i]) + (settings["qqq_shift"] / 100 if i == 0 else 0)
        sleeve["reserve_eligible"] = sleeve["name"] == "BIL"
    robust = portfolio.search_portfolios(lower_sleeves, data["correlations"], settings["target"]/100,
        nominal["floor"], starting_weights=portfolio.equal_weights(len(lower_sleeves)),
        switching_cost=settings["cost_bp"]/10000, volatility_limit=settings["vol_limit"]/100)
    comparisons = {name: measure(item["weights"], settings, data, bound, nominal["floor"])
                   for name, item in nominal["results"].items() if item is not None}
    selected = None if robust is None else measure(dict(zip(allocation.FUNDS, robust["weights"])), settings, data, bound, nominal["floor"])
    funds = [{"fund": f, "annual_mean_pct": 100*float(bound["means"][i]),
              "bootstrap_standard_error_pp": 100*float(bound["se"][i]),
              "lower_mean_pct": 100*float(bound["lower"][i])} for i,f in enumerate(allocation.FUNDS)]
    return {"settings": settings, "nominal": nominal, "selected": selected,
            "feasible": 0 if robust is None else robust["feasible"], "comparisons": comparisons,
            "asset_bounds": funds, "critical_value": bound["critical"], "confidence": confidence,
            "block_months": block_months, "replicates": spec["replicates"], "seed": spec["seed"],
            "return_start": dates[0], "return_end": dates[-1],
            "stop": None if selected else "No mix meets the target after the uncertainty allowance within the risk and reserve limits."}


def drawdown_status(peak=None, current=None):
    limit = policy()["user_approved"]["drawdown_pause_pct"] / 100
    if peak is None or current is None:
        return {"status": "NOT OBSERVED", "drawdown_pct": None,
                "reason": "No actual paper NAV/high-water mark supplied. Do not treat this as a pass."}
    if not all(isinstance(x, (float, int)) and not isinstance(x, bool) and math.isfinite(x) for x in (peak, current)) or peak <= 0 or current < 0 or current > peak:
        raise ValueError("Use finite NAVs, peak > 0 and 0 <= current <= peak; update the peak after a new high.")
    dd = 1 - current / peak
    paused = dd >= limit - 1e-12
    return {"status": "PAUSE AND REVIEW" if paused else "BELOW PAUSE TRIGGER", "drawdown_pct": 100*dd,
            "reason": "Pause new allocations and discretionary rebalancing; no automatic liquidation." if paused else "This observation is below the trigger; other gates still apply."}


def apply_policy(result, peak=None, current=None):
    """Add the revised eligibility rule to the original cross-component gate."""
    import monitor
    result = copy.deepcopy(result)
    study = assess(result["portfolio_settings"])
    result["nominal_portfolio"] = copy.deepcopy(result["portfolio"])
    result["portfolio"]["results"] = {name: study["comparisons"].get(name)
        for name in ("Equal weight", "Inverse volatility")}
    result["portfolio"]["results"]["Constrained"] = study["selected"]
    result["portfolio"]["feasible"] = study["feasible"]
    result["portfolio"]["stop"] = study["stop"]
    # Use the existing accepted assessment only if the original engine accepted it.
    assessment = None
    if not result["ai_guard_errors"]:
        ai_rule = next((r for r in result["gate"]["rules"] if r["check"] == "AI evidence challenge"), None)
        assessment = ai_rule["observed"].split(";")[0] if ai_rule else None
    result["gate"] = monitor.release_gate(result["company_metrics"], result["portfolio"], assessment)
    dd = drawdown_status(peak, current)
    result["gate"]["rules"] += [
        {"check": "Return estimation allowance", "status": "PASS" if study["selected"] else "FAIL",
         "observed": f"{study['feasible']} qualifying mixes", "boundary": "Simultaneous conservative net estimate >= selected target"},
        {"check": "Observed drawdown", "status": dd["status"], "observed": "Not supplied" if dd["drawdown_pct"] is None else f"{dd['drawdown_pct']:.3f}%", "boundary": "Pause at 10% or greater from peak"}]
    if not study["selected"]:
        result["gate"]["reasons"].append(study["stop"])
    if dd["status"] in ("PAUSE AND REVIEW", "NOT OBSERVED"):
        result["gate"]["reasons"].append(dd["reason"])
    result["gate"]["eligible_for_committee_review_only"] = not result["gate"]["reasons"]
    result["gate"]["new_allocation_status"] = "PAUSE AND REVIEW" if dd["status"] == "PAUSE AND REVIEW" else ("REVIEW REQUIRED" if result["gate"]["reasons"] else "ELIGIBLE FOR COMMITTEE REVIEW")
    if not result["company_metrics"]["valid"]:
        result["gate"]["new_allocation_status"] = "BLOCKED — INVALID CORPORATE MODEL"
    result["investment_action"] = "Continue paper research; defer allocation because no mix clears the uncertainty screen." if not study["selected"] else "Pilot on paper only; all corporate, evidence and monitoring gates still apply."
    if dd["status"] == "PAUSE AND REVIEW":
        result["investment_action"] = "Pause new allocations and discretionary rebalancing; review the drawdown before resuming."
    if not result["company_metrics"]["valid"]:
        result["investment_action"] = "Stop allocation review: repair the corporate accounting failure."
    result["uncertainty"] = study
    result["drawdown"] = dd
    result["mandate_version"] = policy()["version"]
    return result


def five_year_paths(weights, settings, replicates=5000):
    """Counterfactual path diagnostic, not a forecast or a simulated review policy.

    Joint blocks preserve within-block serial and cross-fund dependence. Holdings
    drift within years; rebalance annually with measured turnover and costs.
    Continue paths after a pause signal ONLY to diagnose the ungated allocation.
    """
    values, _ = read_returns(settings["window"])
    p = policy(); spec = p["uncertainty_method"]
    years = p["user_approved"]["investment_horizon_years"]
    idx = block_indices(len(values), years*12, replicates, spec["block_months"], spec["seed"]+1)
    paths = values[idx]
    w = np.array([weights[f] for f in allocation.FUNDS])
    rate = settings["cost_bp"] / 10000
    initial_cost = portfolio.one_way_turnover(w.tolist(), portfolio.equal_weights(len(w))) * rate
    holdings = np.tile(w * (1-initial_cost), (replicates, 1))
    peak = np.ones(replicates)
    worst = np.full(replicates, initial_cost)
    for month in range(years*12):
        holdings *= 1 + paths[:, month, :]
        nav = holdings.sum(axis=1)
        if (month+1)%12 == 0 and month+1 < years*12:
            turnover = abs(holdings / nav[:,None] - w).sum(axis=1)/2
            nav *= 1 - rate*turnover
            holdings = nav[:,None]*w
        peak = np.maximum(peak,nav)
        worst = np.maximum(worst, 1-nav/peak)
    inflation = p["planning_inflation_pct"]/100
    real_cagr = (nav / (1+inflation)**years)**(1/years)-1
    return {"paths": replicates, "seed": spec["seed"]+1, "years": years,
            "real_cagr_p10_pct": float(np.quantile(real_cagr,.1)*100),
            "real_cagr_median_pct": float(np.quantile(real_cagr,.5)*100),
            "real_cagr_p90_pct": float(np.quantile(real_cagr,.9)*100),
            "resampled_share_reaching_real_goal_pct": float(np.mean(real_cagr >= p["user_approved"]["real_growth_annual_pct"]/100)*100),
            "resampled_share_hitting_pause_pct": float(np.mean(worst >= p['user_approved']['drawdown_pause_pct']/100-1e-12)*100),
            "max_drawdown_median_pct": float(np.median(worst)*100),
            "scope": "Historical resampling frequencies, not forecast probabilities. Counterfactual annual rebalancing continues after the pause threshold solely for diagnosis; actual review/resumption is not simulated. Monthly data miss intramonth losses. Fixed planning inflation; future regimes and parameter error not covered."}


def source_hashes():
    names = ["data/prices.csv", "data/cpi-vintages.json", "data/amazon-inputs.json", "data/mandate-2026-12-10.json",
             "uncertainty.py", "run_uncertainty.py", "allocation.py", "portfolio.py", "monitor.py", "corporate.py", "requirements.txt"]
    return {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in names}


if __name__ == "__main__":
    print(NOTICE)
    print(json.dumps(assess(), indent=2, allow_nan=False))
