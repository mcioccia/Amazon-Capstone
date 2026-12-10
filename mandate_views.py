"""I used OpenAI Codex for this view. Education only; not investment advice."""
import json
from pathlib import Path
import altair as alt
import pandas as pd
import streamlit as st
import uncertainty as u


def render(result):
    st.subheader("A goal first. An uncertainty test second.")
    st.caption("Revised policy · 10 December 2026 · Five-year horizon · No planned withdrawals")
    p = u.policy()
    a,b,c = st.columns(3)
    a.metric("Annual real-growth goal", f"{p['user_approved']['real_growth_annual_pct']:.1f}%")
    b.metric("Nominal planning hurdle", f"{u.nominal_target_pct():.3f}%")
    c.metric("Pause: drop from peak", f"{p['user_approved']['drawdown_pause_pct']:.1f}%")
    st.write("The 5.575% hurdle compounds a 3% real-growth goal with the retained 2.5% course planning inflation estimate. That estimate is separate from the historical CPI reserve signal. The annual arithmetic return screen does not establish five-year compounded success.")
    if "uncertainty" not in result:
        st.warning("You are viewing the archived engine and its old mandate. Click Load revised mandate to apply the uncertainty and drawdown rules. The original locked test remains unchanged.")
        return
    s = result["uncertainty"]
    if not s.get("asset_bounds"):
        st.error(s["stop"])
        return
    if s["selected"]:
        st.success(f"{s['feasible']:,} mixes clear the uncertainty-inclusive screen. Other evidence and monitoring gates still apply.")
    else:
        st.error("No qualifying allocation after the uncertainty allowance. Keep the objective; continue paper research and defer allocation.")
    st.caption(f"Selected target {s['settings']['target']:.3f}% · {s['settings']['window']} monthly returns · ordinary qualifying mixes {s['nominal']['feasible']:,} · uncertainty-qualified mixes {s['feasible']:,}")
    records=[]
    for name,x in s["comparisons"].items():
        records.append({"Portfolio": "Nominal candidate" if name == "Constrained" else name,
                        "Net estimate (%)":100*x["net"], "Conservative bound (%)":100*x["lower_net"],
                        "Allowance (pp)":x["haircut_pp"], "Volatility (%)":100*x["risk"],
                        "Nominal verdict":x["nominal_verdict"], "With uncertainty":x["verdict"],
                        "Failed rules":"; ".join(x["rules"]) or "None"})
    frame=pd.DataFrame(records)
    st.dataframe(frame,hide_index=True,width="stretch",column_config={key:st.column_config.NumberColumn(format="%.3f") for key in ("Net estimate (%)","Conservative bound (%)","Allowance (pp)","Volatility (%)")})
    plot=frame.melt(id_vars=["Portfolio"],value_vars=["Net estimate (%)","Conservative bound (%)"],var_name="Measure",value_name="Annual return (%)")
    bars=alt.Chart(plot).mark_bar(cornerRadiusEnd=4).encode(x=alt.X("Annual return (%):Q"),y=alt.Y("Portfolio:N",title=None),
        yOffset="Measure:N",color=alt.Color("Measure:N",scale=alt.Scale(range=["#b46712","#087f8c"]),legend=alt.Legend(orient="bottom")),
        tooltip=["Portfolio","Measure",alt.Tooltip("Annual return (%):Q",format=".3f")])
    hurdle=alt.Chart(pd.DataFrame({"Hurdle":[s["settings"]["target"]]})).mark_rule(strokeDash=[5,4],color="#122b45").encode(x="Hurdle:Q")
    st.altair_chart((bars+hurdle).properties(height=240),width="stretch")
    st.caption("Dashed line: selected target. The conservative bound concerns uncertainty in the estimated mean; it is not a future realized-return floor.")
    with st.expander("Trace the allowance from fund estimates"):
        st.write(f"{s['replicates']:,} circular joint block resamples; {s['block_months']}-month blocks; seed {s['seed']}; approximate {100*s['confidence']:.0f}% simultaneous bounds. Critical value {s['critical_value']:.4f}. Each fund lower bound = annual mean − critical value × bootstrap standard error. Weighted lower bounds minus switching cost form the portfolio bound.")
        st.dataframe(pd.DataFrame(s["asset_bounds"]),hide_index=True,width="stretch")
        st.caption("Joint month vectors preserve fund co-movement and within-block dependence. Simultaneous asset bounds address selection across long-only mixes, but finite-sample coverage is not guaranteed. Covariance, regime and inflation risks remain.")
    st.markdown("#### Your 10% drawdown rule")
    dd=result["drawdown"]
    st.metric("Observed drawdown status",dd["status"])
    st.write(dd["reason"])
    if dd["drawdown_pct"] is not None:
        st.write(f"Entered peak-to-current decline: {dd['drawdown_pct']:.3f}%.")
    st.caption("Use the sidebar NAV fields only for observed paper values. This app has no live NAV feed. Do not enter simulated values as observations. The trigger pauses allocation/rebalancing, not losses; no automatic sale occurs.")
    path=Path(__file__).resolve().parent/"outputs/mandate-2026-12-10/analysis.json"
    if path.exists():
        saved=json.loads(path.read_text(encoding="utf-8"))
        with st.expander("Saved target, window and method stresses · revised base"):
            rows=[]
            for x in saved["scenarios"]:
                rows.append({"Case":x["name"],"Target (%)":x["settings"]["target"],"Months":x["settings"]["window"],
                             "Original nominal weights":x["fixed_candidate"]["verdict"],"Nominal mixes":x["nominal_feasible"],"Uncertainty-qualified mixes":x["robust_feasible"]})
            st.dataframe(pd.DataFrame(rows),hide_index=True,width="stretch")
            st.caption("Saved 10 December study; sidebar edits do not change this archive. A passing replacement does not mean the original allocation survived. Short windows are sensitivity cases, not a reason to discard the failing full history.")
        with st.expander("Five-year compound growth and drawdown · historical resampling"):
            st.dataframe(pd.DataFrame([{"Candidate":name,**{k:v for k,v in x.items() if k.endswith("pct")}} for name,x in saved["five_year_paths"].items()]),hide_index=True,width="stretch")
            st.warning("These are resampling frequencies, not probabilities of future returns. Counterfactual paths rebalance annually after a drawdown solely for diagnosis; actual pause/review decisions are not simulated. Inflation stays at the planning estimate, and monthly data miss intramonth declines.")
    st.link_button("Open the revised mandate","https://github.com/mcioccia/Amazon-Capstone/blob/main/docs/mandate.md")
    st.link_button("Open full uncertainty evidence","https://github.com/mcioccia/Amazon-Capstone/blob/main/docs/uncertainty-analysis.md")
