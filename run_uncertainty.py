"""I used OpenAI Codex for this runner. Education only; not investment advice."""
import copy
from datetime import datetime, timezone
import json
from pathlib import Path
import allocation
import governance
import monitor
import reporting
import uncertainty as u

ROOT = Path(__file__).resolve().parent
DEST = ROOT / "outputs/mandate-2026-12-10"


def markdown(record):
    base = record["base"]
    p = record["policy"]
    lines = [u.NOTICE, "", "# Mandate and uncertainty results — December 10, 2026", "",
        "This is a new, disclosed analysis using the unchanged archived data. It is not another locked prediction or a live investment result.", "",
        f"My approved objective is {p['user_approved']['real_growth_annual_pct']:.1f}% real annual growth over five years, with no withdrawals. With the retained 2.5% course planning inflation assumption, the nominal annual planning hurdle is **{u.nominal_target_pct():.3f}%**. The exact compounded hurdle is used, not rounded to 5.58% in calculations.", "",
        "The one-year paper pilot is distinct from the five-year investment horizon. A 10% or greater peak-to-current drawdown pauses new allocations and discretionary rebalancing for review; it is not an automatic sale or a maximum-loss guarantee. No actual paper NAV has been supplied, so the observed drawdown status is NOT OBSERVED.", "",
        "## What the revised screen found", "",
        f"Ordinary estimated-return constraints admit **{base['nominal']['feasible']:,}** grid mixes. After the simultaneous uncertainty allowance, **{base['feasible']:,}** qualify.", "",
        "| Portfolio | Net estimate (%) | Conservative net bound (%) | Haircut (pp) | Volatility (%) | Nominal verdict | Uncertainty-inclusive verdict |", "| --- | ---: | ---: | ---: | ---: | --- | --- |"]
    for name, x in base["comparisons"].items():
        lines.append(f"| {name} | {100*x['net']:.3f} | {100*x['lower_net']:.3f} | {x['haircut_pp']:.3f} | {100*x['risk']:.3f} | {x['nominal_verdict']} | {x['verdict']} |")
    lines += ["", "Constrained in the table means the nominal minimum-volatility candidate before the uncertainty check; it is not an approved allocation.", ""]
    nominal = base["nominal"]["results"]["Constrained"]
    if nominal:
        lines += ["Nominal candidate weights: " + ", ".join(f"{f} {100*w:.0f}%" for f,w in nominal["weights"].items()) + ".", ""]
    selected = base["selected"]
    lines += ["Uncertainty-qualified weights: " + (", ".join(f"{f} {100*w:.0f}%" for f,w in selected["weights"].items()) if selected else "**none**") + ".", "",
              "**Action:** " + record["integrated"]["investment_action"], "", "**System:** revise before decision use. These results do not authorize real funding.", "",
              "## How the allowance was sized", "",
              f"I used {base['replicates']:,} joint circular block resamples, {base['block_months']}-month blocks, seed {base['seed']}, and an approximate {100*base['confidence']:.0f}% simultaneous lower-bound procedure. The common critical value is {base['critical_value']:.6f}. These are disclosed implementation choices, fixed before running the study; the client did not choose the statistical method.", "",
              "For each fund, annual mean = 12 × monthly mean. Bootstrap standard error is the sample standard deviation of the resampled annual means. The critical value is the 90th percentile of the largest standardized positive mean error across the six funds. Asset lower bound = observed mean − critical value × standard error. For a long-only portfolio, the conservative net bound is the weight-averaged asset bounds minus its initial switching cost. This simultaneous construction addresses selection among many mixes more conservatively than applying a pointwise interval only to the winning mix.", "",
              "The bounds are approximate and model-dependent, not an exact 90% guarantee. Only 59 monthly returns are available; dependence beyond blocks, nonstationarity, regime changes, inflation uncertainty and covariance estimation error remain. Return uncertainty is not the same as volatility or a prediction interval for next year's realized return.", "",
              "| Fund | Annual historical mean (%) | Bootstrap SE (pp) | Simultaneous lower mean (%) |", "| --- | ---: | ---: | ---: |"]
    for row in base["asset_bounds"]:
        lines.append(f"| {row['fund']} | {row['annual_mean_pct']:.3f} | {row['bootstrap_standard_error_pp']:.3f} | {row['lower_mean_pct']:.3f} |")
    lines += ["", "## Target and method stresses", "",
        "Every row resets all other independent settings to revised base. Fixed candidate means the new nominal base weights held unchanged; replacement search is reported separately. All costs are measured from the same original equal-weight starting holdings.", "",
        "| Scenario | Target (%) | Window | Fixed candidate: nominal / uncertainty | Replacement nominal / uncertainty count |", "| --- | ---: | ---: | --- | ---: |"]
    for row in record["scenarios"]:
        fixed = row["fixed_candidate"]
        lines.append(f"| {row['name']} | {row['settings']['target']:.3f} | {row['settings']['window']} | {fixed['nominal_verdict']} / {fixed['verdict']} | {row['nominal_feasible']} / {row['robust_feasible']} |")
    lines += ["", "Lower and higher targets are sensitivity cases, not replacement mandates. No failing objective is reduced to manufacture a pass. Full changed inputs, fixed-weight numbers and any replacement weights are in the JSON record.", "",
        "The 48- and 36-month replacement searches admit uncertainty-qualified mixes, while full history admits none. The fixed base candidate fails the uncertainty check in every tested case. This window dependence is evidence of instability; selecting the favorable window would not be independent validation and does not replace the full-history base.", "",
        "## Five-year compounding and drawdown diagnostic", "",
        "The annual arithmetic screen does not establish the five-year real compounded goal. Separate historical block-resampled paths use drifting holdings within each year, annual rebalancing, initial and annual switching costs, no withdrawals and constant 2.5% planning inflation. No extra fund-expense subtraction is made from adjusted-price returns; taxes, advisory fees and future inflation shocks are not modeled.", "",
        "These are counterfactual ungated paths: they continue after a drawdown signal only to expose risk, not to simulate a committee's unknown response or the approved pause policy. The figures below are resampling frequencies, not probabilities of future success. Monthly observations can miss intramonth breaches.", "",
        "| Candidate | Real CAGR p10 (%) | Median (%) | p90 (%) | Paths reaching 3% real (%) | Paths hitting 10% drawdown (%) |", "| --- | ---: | ---: | ---: | ---: | ---: |"]
    for name,x in record["five_year_paths"].items():
        lines.append(f"| {name} | {x['real_cagr_p10_pct']:.3f} | {x['real_cagr_median_pct']:.3f} | {x['real_cagr_p90_pct']:.3f} | {x['resampled_share_reaching_real_goal_pct']:.2f} | {x['resampled_share_hitting_pause_pct']:.2f} |")
    lines += ["", "## Decision limits and next evidence", "",
        "The revised goal is independent of the historical fund average. That removes the circular target construction; it does not make the historical estimates reliable forecasts. A failure under the uncertainty rule supports continuing research and deferring allocation. The original $210bn corporate test, dates, prediction and outputs remain intact; its 7.49% portfolio pass belongs to the older mandate. A revised-input AI review is still required because the archived base review is invalidated by the changed target.", "",
        "Yahoo redistribution terms and the missing October 2025 CPI observation remain separate provenance issues to resolve. This study does not mark them resolved. Fresh Capstone partner reproduction and final recordings remain pending.", "",
        "## Reproduce and inspect", "", "Run `python run_uncertainty.py` from the Capstone folder. Source/code hashes and UTC run time are in `outputs/mandate-2026-12-10/analysis.json`; the configuration is `data/mandate-2026-12-10.json`. The original engines, price file and locked experiment are not overwritten.", "",
        "Method sources: [CFA Institute: IPS objectives and constraints](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/basics-of-portfolio-planning-and-construction), [NIST: uncertainty of a mean](https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm), [Hyndman and Athanasopoulos: block bootstrap rationale](https://otexts.com/fpp3/advanced.html#bootstrapping-and-bagging). These explain principles; they do not endorse the selected goal or certify this custom implementation."]
    return "\n".join(lines) + "\n"


def main():
    print(u.NOTICE, flush=True)
    started = datetime.now(timezone.utc).isoformat()
    archive = reporting.load_experiment()
    baseline = u.assess()
    settings = u.revised_settings()
    p = u.policy(); stress = p["prespecified_stresses"]
    nominal = baseline["nominal"]["results"]["Constrained"]
    fixed_weights = nominal["weights"] if nominal else dict(zip(allocation.FUNDS, allocation.BENCH))
    cases = [("Revised base", {}, {}),
             *[(f"Target {delta:+.1f} pp", {"target": settings["target"]+delta}, {}) for delta in stress["target_shifts_pp"] if delta],
             ("Legacy 7.49% target", {"target": stress["legacy_target_pct"]}, {}),
             *[(f"Window {w} months", {"window": w}, {}) for w in stress["windows_months"]],
             *[(f"Cost {c} bp", {"cost_bp":float(c)}, {}) for c in stress["switching_costs_bp"]],
             ("BIL floor 20%", {"reserve":float(stress["bil_floor_pct"])}, {}),
             ("Volatility ceiling 9%", {"vol_limit":float(stress["volatility_limit_pct"])}, {}),
             ("Earlier CPI vintage", {"lag":stress["cpi_lag_days"]}, {}),
             *[(f"Blocks {b} months", {}, {"block_months":b}) for b in p["uncertainty_method"]["sensitivity_blocks"]],
             ("95% simultaneous bounds", {}, {"confidence":p["uncertainty_method"]["sensitivity_confidence"]})]
    rows=[]
    for name,changed,method in cases:
        inputs = copy.deepcopy(settings) | changed
        outcome = baseline if name == "Revised base" else u.assess(inputs, **method)
        _,_,data,bound = u.context(inputs["window"], outcome["block_months"], outcome["confidence"])
        fixed = u.measure(fixed_weights, inputs, data, bound, outcome["nominal"]["floor"])
        rows.append({"name":name, "changed_inputs":changed, "method_changes":method, "settings":inputs,
                     "fixed_candidate":fixed, "nominal_replacement":outcome["nominal"]["results"]["Constrained"],
                     "robust_replacement":outcome["selected"], "nominal_feasible":outcome["nominal"]["feasible"],
                     "robust_feasible":outcome["feasible"], "stop":outcome["stop"]})
        print(f"{name}: nominal {outcome['nominal']['feasible']}; uncertainty {outcome['feasible']}",flush=True)
    paths={}
    for name,item in baseline["nominal"]["results"].items():
        if item:
            paths[name]=u.five_year_paths(item["weights"],settings)
    if baseline["selected"]:
        paths["Uncertainty-qualified"]=u.five_year_paths(baseline["selected"]["weights"],settings)
    original_weights=archive["before"]["portfolio"]["results"]["Constrained"]["weights"]
    _,_,data,bound=u.context(settings["window"])
    original_assessed=u.measure(original_weights,settings,data,bound,baseline["nominal"]["floor"])
    live=reporting.current_presentation(monitor.run(portfolio_settings=settings, review=reporting.load_completed_review()))
    live=u.apply_policy(live)
    record={"disclosure":u.NOTICE, "started_utc":started, "completed_utc":datetime.now(timezone.utc).isoformat(),
            "policy":p, "source_hashes":u.source_hashes(), "base":baseline,
            "old_candidate_under_new_rules":original_assessed,"scenarios":rows,"five_year_paths":paths,
            "integrated":live, "original_locked_experiment_integrity":"PASS",
            "scope":"Disclosed post-feedback analysis, not an AI-off prediction, independent holdout, current data refresh or human cold run."}
    reporting.load_experiment()
    DEST.mkdir(parents=True,exist_ok=True)
    (DEST/"analysis.json").write_text(json.dumps(record,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    report=markdown(record)
    (DEST/"visible-result.md").write_text(report,encoding="utf-8")
    (ROOT/"docs/uncertainty-analysis.md").write_text(report,encoding="utf-8")
    (DEST/"committee-packet.md").write_text(governance.committee_packet(live),encoding="utf-8")
    print("Saved:",DEST,flush=True)


if __name__ == "__main__":
    main()
