"""OpenAI Codex assisted. Educational purposes only; not investment advice.

Committee-facing presentation of code-computed and verified saved results.
"""
import html
import json
from datetime import datetime
from zoneinfo import ZoneInfo
import altair as alt
import pandas as pd
import streamlit as st
import reporting
import terminal_views

NAVY, TEAL, AMBER = "#122b45", "#087f8c", "#b46712"


def apply_style():
    st.markdown("""<style>
    .block-container{max-width:1560px;padding:2rem 2.6rem 4rem}
    h1,h2,h3{letter-spacing:-.035em} h2{font-size:1.65rem!important}
    p,li{line-height:1.65} [data-testid="stSidebar"]{border-right:1px solid #dae2e8}
    [data-testid="stSidebar"] .block-container{padding-top:1.4rem}
    [data-testid="stMetric"]{background:#fff;border:1px solid #dce4eb;border-radius:12px;padding:17px 19px;box-shadow:0 3px 14px #122b4505}
    [data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p{color:#46576a!important;font-size:.78rem}
    [data-testid="stMetricValue"], [data-testid="stMetricValue"] div{color:#122b45!important;font-variant-numeric:tabular-nums;letter-spacing:-.04em}
    [data-testid="stTabs"] [role="tablist"]{gap:5px;border-bottom:1px solid #d5dfe8;padding-bottom:4px}
    [data-testid="stTabs"] [role="tab"]{padding:12px 17px;border-radius:7px 7px 0 0;font-weight:600}
    [data-testid="stTabs"] [aria-selected="true"]{background:#e5eef2;color:#075f6b}
    [data-testid="stExpander"]{background:#fff;border-color:#dce4eb;border-radius:10px}
    [data-testid="stDataFrame"]{border:1px solid #dce4eb;border-radius:9px}
    .masthead{display:flex;justify-content:space-between;align-items:center;border-radius:7px;background:#eaf0f5;padding:12px 16px;margin-bottom:19px;color:#40566b;font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase}
    .masthead strong{color:#122b45;letter-spacing:.1em}
    .hero{position:relative;background:#122b45;border-radius:16px;padding:23px 30px;color:#fff;overflow:hidden;margin:16px 0 19px;border-top:4px solid #d6a354}
    .hero:after{content:"";position:absolute;right:-60px;top:-110px;width:420px;height:420px;border:1px solid #ffffff16;border-radius:50%;pointer-events:none}
    .hero h1{color:#fff!important;font-size:clamp(1.8rem,2.5vw,2.6rem)!important;line-height:1.12;max-width:920px;margin:7px 0 9px}
    .hero p{color:#d1e1ed;max-width:900px;font-size:15px;margin:0}
    .eyebrow{font-size:11px;font-weight:700;letter-spacing:.15em;text-transform:uppercase;color:#9cdde2}
    .decision{background:#fff;border:1px solid #dce4eb;border-left:4px solid #087f8c;border-radius:10px;padding:19px 23px;min-height:150px}
    .decision.revise{border-left-color:#b46712;background:#fffaf0}
    .decision .label{font-size:11px;font-weight:700;letter-spacing:.12em;color:#526477;text-transform:uppercase}
    .decision h3{color:#122b45!important;font-size:1.5rem;margin:5px 0 5px}.decision p{font-size:13px;color:#4a5d6e;margin:0}
    .status-strip{display:flex;flex-wrap:wrap;gap:7px;margin:15px 0 19px}
    .chip{background:#e5eef2;color:#1e5065;border:1px solid #cfdee6;font-size:11px;font-weight:650;border-radius:5px;padding:6px 10px}
    .chip.warn{background:#fff1d6;color:#784807;border-color:#f1d49b}.chip.good{background:#e7f3ed;color:#256246;border-color:#cbe4d5}
    .section-label{color:#667b8e;font-size:11px;font-weight:700;letter-spacing:.14em;margin-top:21px;margin-bottom:6px;text-transform:uppercase}
    .insight{border:1px solid #d6e3e9;border-radius:12px;background:#edf5f7;padding:20px 23px;margin:15px 0}
    .insight b{color:#0d5260}.insight p{margin:5px 0 0;font-size:14px;color:#365363}
    .timeline{border-left:2px solid #d8e1e8;margin:12px 0 12px 5px;padding:0 0 0 18px}
    .timeline div{padding:8px 0}.timeline b{color:#122b45;font-size:13px}.timeline span{display:block;color:#587083;font-size:12px}
    .sidebar-brand{font-size:18px;font-weight:750;letter-spacing:-.03em}.sidebar-brand span{color:#087f8c}
    @media(max-width:850px){.block-container{padding:1.2rem 1rem 3rem}.hero{padding:23px}.masthead{font-size:9px}.decision{min-height:0}
      [data-testid="stMetric"]{padding:12px 10px}
      [data-testid="stMetricValue"], [data-testid="stMetricValue"] div{font-size:1.35rem!important;white-space:normal;overflow:visible;text-overflow:clip}
      [data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p{white-space:normal;overflow:visible;text-overflow:clip}}
    </style>""", unsafe_allow_html=True)


def hero(result, archive):
    case = "Revised mandate · uncertainty included" if "uncertainty" in result else (reporting.selected_case(result, archive) if archive else "Live scenario")
    st.markdown('<div class="masthead"><strong>AMAZON / CAPITAL REVIEW</strong><span>COMMITTEE WORKBENCH · UPDATED 10 DEC 2026</span></div>', unsafe_allow_html=True)
    st.markdown('''<div class="hero"><div class="eyebrow">CORPORATE CASH FLOW × PORTFOLIO DISCIPLINE</div>
    <h1>Evidence before allocation.</h1><p>Follow the capital-spending plan into cash generation, funding needs and the investment committee’s decision.</p></div>''', unsafe_allow_html=True)
    st.caption("I used OpenAI Codex to help build and test this system. I own the analysis and final decision. Educational demonstration, not financial or investment advice.")
    st.markdown('<div class="status-strip"><span class="chip warn">HISTORICAL REHEARSAL</span><span class="chip">'+html.escape(case)+'</span><span class="chip">USD BILLIONS · COVERAGE IN TIMES</span><span class="chip">NO TRADE EXECUTION</span></div>', unsafe_allow_html=True)
    first, second = st.columns(2)
    valid_mix = result["portfolio"].get("results", {}).get("Constrained")
    if result.get("drawdown",{}).get("status") == "PAUSE AND REVIEW":
        action, detail = "Pause and review", result["investment_action"]
    elif not valid_mix:
        action, detail = "Defer allocation", result["investment_action"]
    elif result["gate"]["reasons"]:
        action, detail = "Pilot on paper. Hold new funding.", "A portfolio pass does not clear cash pressure or unresolved investment-payoff evidence."
    else:
        action, detail = "Bring the candidate to review.", "Historical estimates remain insufficient for real-money authorization."
    with first:
        st.markdown(f'<div class="decision"><div class="label">01 / INVESTMENT ACTION</div><h3>{html.escape(action)}</h3><p>{html.escape(detail)}</p></div>', unsafe_allow_html=True)
    with second:
        st.markdown('<div class="decision revise"><div class="label">02 / SYSTEM DECISION</div><h3>Revise before decision use.</h3><p>Paper-pilot policy and base AI review are recorded. Refresh the evidence, resolve concerns and complete independent reproduction before funding.</p></div>', unsafe_allow_html=True)
    st.caption("Amazon information cutoff: 6 Feb 2026 · Fund prices end: Sep 2026 · Portfolio exercise: 30 Oct 2026. These dates do not form a current investment snapshot.")


def experiment_preview(archive):
    comp = archive["comparison"]
    a = comp["company"]
    st.markdown('<div class="section-label">COMPLETED VALIDATION / 06 DECEMBER 2026</div>', unsafe_allow_html=True)
    st.markdown(f'''<div class="insight"><b>The $210bn test: the prediction held; the funding concern intensified.</b>
    <p>Coverage landed at <strong>{a['cash_coverage']['after']:.3f}×</strong>, inside Matt’s range.
    The model needed <strong>${a['additional_borrowing']['after']/1000:.3f}bn of new borrowing in 2027</strong>.
    The portfolio stayed unchanged and passed the original mandate; this archived pass does not establish eligibility under the revised uncertainty rule.</p></div>''', unsafe_allow_html=True)
    st.caption("Open Locked test for the saved prediction, result, funding bridge and immutable GitHub evidence. Sidebar edits affect the live model, never this archive.")


def render_experiment(archive, result):
    comparison, before, after = archive["comparison"], archive["before"], archive["after"]
    c, pred = comparison["company"], comparison["prediction"]
    st.markdown('<div class="section-label">02 / LOCKED CHANGED-INPUT RECORD</div>', unsafe_allow_html=True)
    st.subheader("More spending. Less cash cover.")
    st.write("One independent input changed: 2026 cash capital spending from $200bn to $210bn. The existing later-year spending path recalculated. All other independent company and portfolio assumptions stayed fixed.")
    st.info("Saved experiment · December 6, 2026. Current sidebar selection: " + reporting.selected_case(result, archive) + ". The charts below always show the original committed test.")
    cols = st.columns(3)
    cols[0].metric("2026 coverage · saved test", f"{c['cash_coverage']['after']:.3f}×", f"{c['cash_coverage']['change']:+.3f}× vs base")
    cols[1].metric("New borrowing · 2027", f"${c['additional_borrowing']['after']/1000:.3f}bn", "Cash restored to the $25bn floor", delta_color="off")
    cols[2].metric("2026 cash after capex", f"−${abs(c['cash_after_capex']['after'])/1000:.3f}bn", f"−${abs(c['cash_after_capex']['change'])/1000:.3f}bn vs base")
    left, right = st.columns([1.8, 1])
    with left:
        st.markdown("#### Prediction versus observation")
        values = pd.DataFrame([
            {"Measure":"Predicted center", "Coverage":pred["central_coverage"]},
            {"Measure":"Actual $210bn test", "Coverage":c["cash_coverage"]["after"]},
            {"Measure":"Original $200bn base", "Coverage":c["cash_coverage"]["before"]},
        ])
        band = alt.Chart(pd.DataFrame({"low":[pred["coverage_range"][0]],"high":[pred["coverage_range"][1]]})).mark_rect(color="#cbe4e7",opacity=.55).encode(x="low:Q",x2="high:Q")
        points = alt.Chart(values).mark_point(filled=True,size=130).encode(
            x=alt.X("Coverage:Q",title="Operating cash flow / cash capex (×)",scale=alt.Scale(domain=[.72,1.03],zero=False)),
            y=alt.Y("Measure:N",title=None,sort=list(values["Measure"]),axis=alt.Axis(labelLimit=160)),
            color=alt.Color("Measure:N",scale=alt.Scale(domain=list(values["Measure"]),range=[AMBER,TEAL,NAVY]),legend=None),
            tooltip=["Measure",alt.Tooltip("Coverage:Q",format=".6f")])
        threshold=alt.Chart(pd.DataFrame({"coverage":[1.0]})).mark_rule(color=AMBER,strokeDash=[4,4]).encode(x="coverage:Q")
        labels=points.mark_text(align="left",dx=12,color=NAVY,fontWeight=600).encode(text=alt.Text("Coverage:Q",format=".3f"),color=alt.value(NAVY))
        st.altair_chart((band+threshold+points+labels).properties(height=210),width="stretch")
        st.caption("Shaded band: Matt’s 0.77–0.81× judgment range; not a probability interval. Dashed line: 1.00× cash-spending coverage. An accurate prediction can still describe an investment that needs review.")
    with right:
        st.markdown("#### Prediction first. Result second.")
        meta=archive["run-metadata"]
        locked=datetime.fromisoformat(meta["prediction_commit_time"]).strftime("%I:%M:%S %p").lstrip("0")
        ran=datetime.fromisoformat(meta["started_utc"]).astimezone(ZoneInfo("America/New_York")).strftime("%I:%M:%S %p").lstrip("0")
        st.markdown(f'<div class="timeline"><div><b>{locked} EST · Prediction committed</b><span>Immutable public GitHub record</span></div><div><b>{ran} EST · Model executed</b><span>Fresh base, changed and restored copies</span></div><div><b>29 / 29 checks · Each run</b><span>All ten experiment invariants pass</span></div><div><b>Exact restoration</b><span>Base financials, portfolio and AI acceptance match</span></div></div>',unsafe_allow_html=True)
        st.link_button("Open pre-run commit",reporting.REPO+"/commit/"+reporting.PREDICTION_COMMIT,width="stretch")
    st.divider()
    st.markdown("#### The first two years explain the borrowing")
    cash=[]
    for title, scenario in (("$200bn base",before),("$210bn test",after)):
        for year in scenario["company"]["years"]:
            cash.append({"Year":str(year["year"]),"Case":title,"Ending cash ($bn)":year["balance_sheet"]["cash"]/1000})
    left, right=st.columns([1.15,1])
    with left:
        chart=alt.Chart(pd.DataFrame(cash)).mark_line(point=True,strokeWidth=3).encode(
            x=alt.X("Year:O",title=None),y=alt.Y("Ending cash ($bn):Q",scale=alt.Scale(zero=True)),
            color=alt.Color("Case:N",scale=alt.Scale(domain=["$200bn base","$210bn test"],range=[NAVY,TEAL]),legend=alt.Legend(orient="bottom")),
            tooltip=["Year","Case",alt.Tooltip("Ending cash ($bn):Q",format=".3f")])
        floor=after["company"]["assumptions"]["cash_floor"]/1000
        floor_line=alt.Chart(pd.DataFrame({"floor":[floor]})).mark_rule(color=AMBER,strokeDash=[5,4]).encode(y="floor:Q")
        st.altair_chart((chart+floor_line).properties(height=280),width="stretch")
        st.caption("Ending cash includes modeled financing. Dashed line: $25bn cash floor. Recovery in later years depends on the existing operating and spending assumptions.")
    with right:
        borrowing=[y for y in after["company"]["years"] if y["borrowing"]>.01]
        funding=[{"Year":str(y["year"]),"Before new borrowing ($bn)":(y["balance_sheet"]["cash"]-y["borrowing"])/1000,"New borrowing ($bn)":y["borrowing"]/1000,"Closing cash ($bn)":y["balance_sheet"]["cash"]/1000} for y in borrowing]
        st.dataframe(pd.DataFrame(funding).style.format({k:"{:,.3f}" for k in funding[0] if k!="Year"}),hide_index=True,width="stretch")
        old,new=before["company"]["years"][0],after["company"]["years"][0]
        st.markdown("**Why CFO rises slightly despite more spending**")
        st.write(f"Additional depreciation is ${(new['depreciation']-old['depreciation'])/1000:.3f}bn. Modeled taxes fall by ${(old['taxes']-new['taxes'])/1000:.3f}bn. Depreciation is added back to CFO, leaving that tax effect to offset part of the extra $10bn spending.")
        st.caption("This mechanism does not prove a return on the investment. The modeled borrowing is an assumption, not committed lender capacity.")
    with st.expander("Trace the 2027 cash bridge"):
        bridge=terminal_views.analytics.cash_bridge(after["company"],2027)
        terminal_views._waterfall(bridge["cash_steps"],"2027 · opening cash to the funded cash floor")
    st.markdown("#### What changed—and what did not")
    rows=[]
    for key,label,scale in [("operating_cash_flow","2026 operating cash flow ($bn)",1000),("cash_after_capex","2026 cash after capex ($bn)",1000),("fcff","2026 economic FCFF ($bn)",1000),("final_year_fcff","2030 economic FCFF ($bn)",1000),("cash_coverage","2026 coverage (×)",1),("additional_borrowing","Five-year new borrowing ($bn)",1000)]:
        v=c[key];rows.append({"Measure":label,"Base":v["before"]/scale,"Test":v["after"]/scale,"Signed change":v["change"]/scale})
    st.dataframe(pd.DataFrame(rows).style.format({"Base":"{:,.3f}","Test":"{:,.3f}","Signed change":"{:+,.3f}"}),hide_index=True,width="stretch")
    st.success("Portfolio unchanged: 15% QQQ · 5% ONEQ · 15% VUG · 65% BIL · 0% IEF/LQD. Mandate PASS. This does not clear the combined review requirement.")
    st.warning("The saved base AI review does not validate the $210bn inputs. The fingerprint and prompt guards correctly reject it. A scenario-specific review would be needed before relying on its interpretation.")
    with st.expander("Accounting checks, input isolation and full audit trail"):
        st.dataframe(pd.DataFrame([{"Run":name, "Passed":v["passed"],"Total":v["total"],"Cash floor passes":v["cash_floor_pass"],"Maximum residual ($m)":v["maximum_absolute_residual_usdm"]} for name,v in comparison["checks"].items()]),hide_index=True,width="stretch")
        st.dataframe(pd.DataFrame([{"Invariant":k.replace("_"," "),"Passed":v} for k,v in comparison["invariants"].items()]),hide_index=True,width="stretch")
        st.caption("Residuals are floating-point rounding, below $0.01 million. All signed cash flows are retained. No new AI call was made during the test.")
        st.markdown(reporting.experiment_markdown(archive))
        st.download_button("Download saved comparison (JSON)",json.dumps(comparison,indent=2),"capex-210bn-comparison.json","application/json",key="saved_test_json")
    st.caption("Authorship: Matt states the final prediction was independently written with AI off. His dated clarification and earlier AI assistance remain disclosed; the pre-run archive is unaltered.")
    st.link_button("Read prediction and authorship record",reporting.REPO+"/blob/main/docs/locked-changed-input.md")


def evidence_register(result):
    st.subheader("Completed evidence and remaining work")
    frame=pd.DataFrame(result["evidence_register"])
    frame["Open record"]=frame["File"].map(lambda p:reporting.REPO+"/blob/main/"+p.replace("\\","/"))
    st.dataframe(frame[["Evidence","Status","Open record"]],hide_index=True,width="stretch",column_config={"Open record":st.column_config.LinkColumn("Evidence link",display_text="Open on GitHub")})
    st.caption("Recorded evidence is not a favorable finding or committee authorization. The fresh Capstone cold run and final recording/access checks remain pending.")


if __name__ == "__main__":
    print(reporting.NOTICE)
