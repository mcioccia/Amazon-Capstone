"""OpenAI Codex assisted. Educational purposes only; not investment advice."""
from pathlib import Path
import monitor
import analytics
import governance

ROOT=Path(__file__).resolve().parent

def main():
    result=monitor.run()
    monitor.write_output(result,ROOT/"outputs/base-result.json")
    c=result["company_metrics"]
    lines=[monitor.NOTICE,"", "# Visible base result — historical rehearsal", "",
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
    lines.extend(["","Accounting checks: "+("PASS" if c["valid"] else "FAIL")+". Actual AI review: pending. Monitoring policy: proposed, not yet approved.","",
                  "Full linked annual statements, assumptions, units and checks are in [base-result.json](base-result.json)."])
    (ROOT/"outputs/visible-result.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    diagnostics=analytics.portfolio_diagnostics(result["portfolio"],result["portfolio_settings"])
    boundary=analytics.capex_break_even(result["company_inputs"])
    deep={"disclosure":monitor.NOTICE,"portfolio_diagnostics":diagnostics,"capex_coverage_boundary":boundary,
          "cash_bridges":[analytics.cash_bridge(result["company"],y["year"]) for y in result["company"]["years"]],
          "disclosed_development_scenarios":analytics.scenario_library()}
    monitor.write_output(deep,ROOT/"outputs/dashboard-analytics.json")
    (ROOT/"outputs/committee-packet.md").write_text(governance.committee_packet(result,diagnostics),encoding="utf-8")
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
    (ROOT/"outputs/deeper-diagnostics.md").write_text("\n".join(detail)+"\n",encoding="utf-8")
    print(monitor.NOTICE)
    print("Saved base result, visible result, dashboard analytics, deeper diagnostics and committee packet.")

if __name__=="__main__":
    main()
