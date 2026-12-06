"""OpenAI Codex assisted. Educational purposes only; not investment advice."""
from pathlib import Path
import monitor
import analytics
import governance
import reporting
import json

ROOT=Path(__file__).resolve().parent
DEST=ROOT/"outputs/dashboard-2026-12-06"

def main():
    DEST.mkdir(parents=True,exist_ok=True)
    archive=reporting.load_experiment()
    result=reporting.current_presentation(monitor.run(review=reporting.load_completed_review()))
    if result["company"] != archive["before"]["company"] or result["portfolio"] != archive["before"]["portfolio"]:
        raise ValueError("Current base financials differ from the archived test baseline.")
    monitor.write_output(result,DEST/"reviewed-base-result.json")
    c=result["company_metrics"]
    lines=[governance.AI_DISCLOSURE,"",governance.EDUCATION_DISCLOSURE,"", "# Current committee result — December 6, 2026", "",
           "Not a current trade authorization. Amazon information cutoff: February 6, 2026. Portfolio exercise: October 30, 2026; prices end September 2026.","",
           "## Modeled Amazon cash pressure","", "All money below is USD billions. Coverage is times.","",
           "| Measure | Base |","| --- | ---: |",
           f"| 2026 cash capex | {c['cash_capex']/1000:.3f} |",
           f"| 2026 operating cash flow | {c['operating_cash_flow']/1000:.3f} |",
           f"| 2026 cash after capex | {c['cash_after_capex']/1000:.3f} |",
           f"| 2026 cash coverage | {c['cash_coverage']:.3f} |",
           f"| 2026 FCFF | {c['fcff']/1000:.3f} |",
           f"| 2030 FCFF | {c['final_year_fcff']/1000:.3f} |",
           f"| Total new borrowing | {c['additional_borrowing']/1000:.3f} |","",
           "## Portfolio estimates","","| Portfolio | Net (%) | Volatility (%) | BIL (%) | Verdict |","| --- | ---: | ---: | ---: | --- |"]
    for name,p in result["portfolio"]["results"].items():
        if p:
            lines.append(f"| {name} | {100*p['net']:.3f} | {100*p['risk']:.3f} | {100*p['reserve']:.1f} | {p['verdict']}: {'; '.join(p['rules']) or 'all mandate tests'} |")
    lines.extend(["","Constrained weights: "+", ".join(f"{k} {v*100:.0f}%" for k,v in result["portfolio"]["results"]["Constrained"]["weights"].items())+".","",
                  "## Integrated decision","",result["investment_action"],"", "**System: "+result["system_decision"]+".**","", "Review reasons:",""])
    lines.extend("- "+reason for reason in result["gate"]["reasons"])
    lines.extend(["","Accounting checks: "+("PASS" if c["valid"] else "FAIL")+". Actual base AI review: accepted by the guards, insufficient evidence assessment. Paper-pilot policy approved December 3; real funding not authorized.","",
                  "Full linked annual statements, assumptions, units and checks are in [reviewed-base-result.json](reviewed-base-result.json)."])
    lines.extend(["", reporting.experiment_markdown(archive), "## Evidence remaining before submission", "", "Fresh Capstone partner cold run, final videos with face visible, corrected transcripts/captions, launch-post review and final access checks remain pending. Matt’s authorship clarification is recorded with the locked prediction; original pre-run artifacts remain intact."])
    (DEST/"visible-result.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    diagnostics=analytics.portfolio_diagnostics(result["portfolio"],result["portfolio_settings"])
    boundary=analytics.capex_break_even(result["company_inputs"])
    deep={"disclosure":monitor.NOTICE,"portfolio_diagnostics":diagnostics,"capex_coverage_boundary":boundary,
          "cash_bridges":[analytics.cash_bridge(result["company"],y["year"]) for y in result["company"]["years"]],
          "disclosed_development_scenarios":analytics.scenario_library()}
    monitor.write_output(deep,DEST/"dashboard-analytics.json")
    (DEST/"committee-packet.md").write_text(governance.committee_packet(result,diagnostics)+"\n"+reporting.experiment_markdown(archive),encoding="utf-8")
    detail=[monitor.NOTICE,"","# Deeper base diagnostics","","Historical rehearsal; all amounts and comparisons are calculated from the saved inputs. These are disclosed development cases, not a fresh locked prediction.","",
            f"- Net-return cushion: {diagnostics['headroom']['net_return_bp']:.4f} basis points.",
            f"- Switching-cost ceiling for the unchanged candidate: {diagnostics['fixed_weight_cost_ceiling_bp']:.4f} basis points per dollar switched.",
            f"- First-year cash-coverage spending boundary: USD {boundary['root_capex']/1000:.3f} billion, holding the other corporate assumptions fixed.","",
            "| Fund | Capital weight (%) | Share of estimated variance (%) | Component annual volatility (pp) |","| --- | ---: | ---: | ---: |"]
    for row in diagnostics["risk_contributions"]:
        detail.append(f"| {row['fund']} | {row['weight_pct']:.1f} | {row['share_of_variance_pct']:.3f} | {row['component_volatility_pp']:.3f} |")
    detail.extend(["","Risk contributions are covariance-based estimates, not measured issuer exposure. Correlation is not holdings overlap.","","| Disclosed stress | Original candidate verdict | Reoptimized verdict | Largest weight change (pp) |","| --- | --- | --- | ---: |"])
    for row in deep["disclosed_development_scenarios"]["portfolio"]:
        optimized=row["reoptimized"]
        move="not available" if row["largest_weight_change_pp"] is None else f"{row['largest_weight_change_pp']:.1f}"
        detail.append(f"| {row['name']} | {row['fixed_holdings']['verdict']} | {optimized['verdict'] if optimized else 'No eligible mix'} | {move} |")
    detail.extend(["","Both implementations measure switching costs from the original equal-weight starting holdings. A passing replacement allocation does not mean the original candidate survived the stress.","","Full assumptions, annual bridge lines, stress outputs and units: [dashboard-analytics.json](dashboard-analytics.json). Committee-ready narrative: [committee-packet.md](committee-packet.md)."])
    (DEST/"deeper-diagnostics.md").write_text("\n".join(detail)+"\n",encoding="utf-8")
    print(monitor.NOTICE)
    print("Saved current reviewed base, visible result, diagnostics and committee packet in outputs/dashboard-2026-12-06. Original experiment and engine baseline unchanged.")

if __name__=="__main__":
    main()
