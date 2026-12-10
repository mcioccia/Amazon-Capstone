"""OpenAI Codex assisted. Educational purposes only; not investment advice."""
from __future__ import annotations
import json
import os
import html
from pathlib import Path
import altair as alt
import pandas as pd
import streamlit as st
import ai_review
import allocation
import monitor
import governance
import analytics
import terminal_views
import reporting
import dashboard
import uncertainty
import mandate_views

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Amazon | Capital & Portfolio Monitor", page_icon="📊", layout="wide")
dashboard.apply_style()

DEFAULTS={"capex":200.0,"aws":24.0,"margin":59.0,"target":uncertainty.nominal_target_pct(),"risk":10.0,"cost":10.0,"window":59,"reserve":3.0}
st.session_state.setdefault("mandate_mode", "revised")
for key,value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key]=value

def reset():
    for key, value in DEFAULTS.items():
        st.session_state[key] = value
    st.session_state["target"] = 7.49
    st.session_state["mandate_mode"] = "archive"
    previous = st.session_state.pop("review", None)
    if previous:
        st.session_state.setdefault("review_history", []).append(previous)
    try:
        st.session_state["review"] = reporting.load_completed_review()
    except (OSError, ValueError):
        pass


def load_revised():
    reset()
    st.session_state["target"] = uncertainty.nominal_target_pct()
    st.session_state["mandate_mode"] = "revised"
    st.session_state["observed_peak"] = None
    st.session_state["observed_nav"] = None


def load_test():
    reset()
    st.session_state["capex"] = 210.0


if "_archive_initialized" not in st.session_state:
    st.session_state["_archive_initialized"] = True
    try:
        st.session_state["review"] = reporting.load_completed_review()
    except (OSError, ValueError) as exc:
        st.session_state["archive_error"] = str(exc)

try:
    experiment = reporting.load_experiment()
except (OSError, ValueError, KeyError) as exc:
    experiment = None
    st.error("Saved experiment unavailable: " + str(exc))


def store_review(record):
    previous=st.session_state.get("review")
    if previous:
        st.session_state.setdefault("review_history",[]).append(previous)
    st.session_state["review"]=record

with st.sidebar:
    st.markdown('<div class="sidebar-brand">AMAZON <span>/</span> CAPITAL</div>', unsafe_allow_html=True)
    st.caption("COMMITTEE RESEARCH / HISTORICAL PILOT")
    st.markdown("#### Select the comparison")
    st.button("Load revised mandate", key="load_revised", on_click=load_revised, width="stretch", type="primary")
    st.button("Load locked $210bn inputs", key="load_locked_test", on_click=load_test, width="stretch", disabled=experiment is None)
    st.button("Restore original base", key="reset", on_click=reset, width="stretch")
    st.caption("The revised mandate applies uncertainty screening. The two original-case buttons open the archived engine; they do not replace the current mandate.")
    st.caption("Active mode: " + st.session_state["mandate_mode"])
    with st.expander("Observed paper NAV — optional"):
        st.number_input("Prior highest paper NAV", min_value=0.01, value=None, key="observed_peak")
        st.number_input("Current paper NAV", min_value=0.0, value=None, key="observed_nav")
        st.caption("Use the same currency/scale. Blank means not observed. No real funds or trades are connected.")
    st.markdown("#### Amazon operating assumptions")
    capex = st.slider("2026 cash capital spending ($bn)",160.0,240.0,None,5.0,key="capex")
    aws = st.slider("2026 AWS revenue growth (%)",16.0,32.0,None,1.0,key="aws")
    margin = st.slider("AWS margin before PPE depreciation (%)",52.0,66.0,None,1.0,key="margin")
    st.caption("Growth fades two percentage points each year. Margin is an analyst assumption, not reported AWS EBITDA.")
    with st.expander("Portfolio mandate and estimates"):
        target = st.number_input("Annual planning hurdle (%)",0.0,40.0,None,0.1,key="target",format="%.3f")
        risk = st.number_input("Annual volatility ceiling (%)",0.5,50.0,None,0.5,key="risk")
        cost = st.number_input("Switching cost (bp per dollar switched)",0.0,200.0,None,1.0,key="cost")
        window = st.selectbox("Monthly return observations",[59,48,36],index=None,key="window")
        reserve = st.number_input("BIL minimum (%) before CPI rule",0.0,100.0,None,1.0,key="reserve")
    st.divider()
    st.caption("Amazon evidence: February 2026\n\nPortfolio prices end: September 2026\n\nPortfolio snapshot: October 30, 2026\n\nBuild started: December 2, 2026")
    st.caption("No live price feed. No trade execution.")

company_inputs = {"capex_2026":capex*1000,"aws_growth":aws/100,"aws_predep_margin":margin/100}
settings = allocation.BASE | {"target":target,"vol_limit":risk,"cost_bp":cost,"window":window,"reserve":reserve}
try:
    result = reporting.current_presentation(monitor.run(company_inputs,settings,st.session_state.get("review")))
    if st.session_state["mandate_mode"] == "revised":
        result = uncertainty.apply_policy(result, st.session_state.get("observed_peak"), st.session_state.get("observed_nav"))
except (ValueError, KeyError, OSError) as exc:
    st.error("The system stopped: " + str(exc))
    st.stop()
if not result["company"]["valid"]:
    st.error("Corporate checks failed. Decision metrics are withheld until the model is repaired.")
    st.dataframe(pd.DataFrame(result["company"]["checks"]),hide_index=True,width="stretch")
    st.stop()
c = result["company_metrics"]
p = result["portfolio"]
mix = p.get("results",{}).get("Constrained")
dashboard.hero(result, experiment)
st.markdown('<div class="section-label">LIVE MODEL / SELECTED SIDEBAR INPUTS</div>', unsafe_allow_html=True)
cols=st.columns(4)
cols[0].metric("2026 operating cash flow",f"${c['operating_cash_flow']/1000:,.1f}bn")
cols[1].metric("2026 cash after capex",terminal_views._billions(c["cash_after_capex"]))
cols[2].metric("Cash spending coverage",f"{c['cash_coverage']:.3f}×")
cols[3].metric("Portfolio net estimate",f"{mix['net']*100:.3f}%" if mix else "No mix")
st.caption("Amazon cards are modeled 2026 results. Cash after capex = operating cash flow − cash purchases; it is distinct from FCFF. Portfolio estimate deducts the one-time switching cost from a historical annual mean.")
overview,mandate_tab,test_tab,company_tab,portfolio_tab,stress_tab,ai_tab,evidence_tab=st.tabs(["Decision","Mandate & uncertainty","Locked test","Amazon cash","Portfolio","Stress lab","AI review","Evidence"])

with mandate_tab:
    mandate_views.render(result)

with overview:
    if "uncertainty" in result:
        st.info("Current mandate: 3% real growth over five years; no withdrawals; 10% drawdown pause. Portfolio eligibility includes the uncertainty allowance. Open Mandate & uncertainty for nominal versus conservative results.")
    else:
        st.warning("Archived engine mode: this case uses the original rules and does not establish eligibility under the revised mandate.")
    if experiment:
        dashboard.experiment_preview(experiment)
    terminal_views.render_base_comparison(result,monitor.run())
    st.subheader("A portfolio pass is one part of the decision")
    left,right=st.columns([1.15,1])
    with left:
        st.markdown("**Shared input: cash spending coverage**")
        st.write(f"USD {c['operating_cash_flow']/1000:,.2f}bn operating cash flow ÷ USD {c['cash_capex']/1000:,.2f}bn cash capex = {c['cash_coverage']:.3f}×.")
        st.write("A result below 1.00× means forecast operating cash flow does not fund that year's cash spending. It calls for review; it does not imply insolvency or a forecast ETF loss.")
        if result["gate"]["reasons"]:
            st.warning(result["gate"]["new_allocation_status"])
        else:
            st.info(result["gate"]["new_allocation_status"])
        for reason in result["gate"]["reasons"]:
            st.write("• " + reason)
    with right:
        st.markdown("**What the integration changes**")
        st.dataframe(pd.DataFrame([
            {"Stage":"Amazon forecast","Output":"Cash coverage, FCFF, borrowing, accounting checks"},
            {"Stage":"AI evidence review","Output":"Cited challenge to the spending-payoff story"},
            {"Stage":"Portfolio engine","Output":"Minimum-volatility eligible mix and two baselines"},
            {"Stage":"Combined monitor","Output":"Require review even when portfolio math passes"},
        ]),hide_index=True,width="stretch")
        st.caption("Policy approved for paper testing on December 3: Amazon cash pressure and its AI evidence concerns require review when the candidate holds QQQ, ONEQ or VUG. These funds are a monitoring proxy, not measured Amazon exposure. Invalid accounts or a failed mandate always block progression. This is not authorization for real funding.")
    with st.expander("Decision rules: what passed and what still needs review",expanded=True):
        st.dataframe(pd.DataFrame(result["gate"]["rules"]),hide_index=True,width="stretch")
        st.caption("A financial pass, an evidence review and committee authorization are separate. These tests never authorize a trade.")
    st.subheader("Watch the capital cycle")
    rows=[]
    for year in result["company"]["years"]:
        for label,amount in [("Operating cash flow",year["cfo"]),("Cash capex",year["capex"]),("FCFF",year["fcff"])]:
            rows.append({"Year":str(year["year"]),"Measure":label,"USD billions":amount/1000})
    series=pd.DataFrame(rows)
    chart=alt.Chart(series).mark_line(point=True,strokeWidth=3).encode(
        x=alt.X("Year:O",title=None),y=alt.Y("USD billions:Q",scale=alt.Scale(zero=True)),
        color=alt.Color("Measure:N",scale=alt.Scale(range=["#f59e0b","#0e7490","#2563eb"]),legend=alt.Legend(orient="bottom")),
        tooltip=["Year","Measure",alt.Tooltip("USD billions:Q",format=".2f")]).properties(height=310)
    st.altair_chart(chart,width="stretch")
    st.caption("Scenario projections for 2026–2030; not management guidance. Earlier investment affects depreciation and later capex responds to AWS capacity assumptions.")

with test_tab:
    if experiment:
        dashboard.render_experiment(experiment, result)
    else:
        st.error("The saved experiment failed its file-integrity check. Restore the original evidence before relying on this view.")

with company_tab:
    terminal_views.render_cash_flow(result)

with portfolio_tab:
    st.subheader("Same mandate. Same two baselines.")
    rows=[]
    for name,item in p.get("results",{}).items():
        if item:
            rows.append({"Portfolio":name,"Net estimate (%)":100*item["net"],"Annual volatility (%)":100*item["risk"],"BIL (%)":100*item["reserve"],"Verdict":item["verdict"],"Failed rule":"; ".join(item["rules"]) or "None"})
    st.dataframe(pd.DataFrame(rows),hide_index=True,width="stretch",column_config={"Net estimate (%)":st.column_config.NumberColumn(format="%.3f"),"Annual volatility (%)":st.column_config.NumberColumn(format="%.3f")})
    if mix:
        weights=pd.DataFrame({"Fund":list(mix["weights"]),"Weight (%)":[100*v for v in mix["weights"].values()]})
        st.altair_chart(alt.Chart(weights).mark_bar(color="#0e7490",cornerRadiusEnd=5).encode(x=alt.X("Weight (%):Q",scale=alt.Scale(domain=[0,100])),y=alt.Y("Fund:N",sort=None),tooltip=["Fund","Weight (%)"]).properties(height=260),width="stretch")
        st.caption(f"{p['feasible']:,} eligible mixes. Switching one-way turnover: {mix['turnover']*100:.2f}%. Cost on a $100,000 illustration: ${mix['cost']*100000:,.2f}.")
    else:
        st.error(p.get("stop") or "No eligible mix. The objective has not been lowered.")
    if p.get("signal"):
        sig=p["signal"]
        st.write(f"CPI signal: {sig['yoy']:.3f}% year over year, from the {sig['vintage']} vintage. Effective BIL floor: {100*p['floor']:.1f}%.")
    st.caption("Volatility is estimated standard deviation, not a maximum-loss promise. QQQ, ONEQ and VUG overlap; their Amazon exposures are not quantified here. The monitor does not translate Amazon capex into ETF expected returns.")
    terminal_views.render_portfolio_risk(result)
    with st.expander("Optional issuer look-through — bring dated fund holdings"):
        st.write("Calculate an issuer exposure from fund holdings. Price correlation is not a substitute for holdings. Incomplete files produce bounds, not a guessed exposure.")
        st.code("fund,issuer,weight_pct,as_of,source",language="text")
        st.caption("Use one holdings date at or before the archived portfolio cutoff; aggregate securities of the same issuer within a fund. Use the exact label AMZN for Amazon. A holdings measurement date alone does not prove it was published by the cutoff. Uploaded sources are not independently verified.")
        holdings_file=st.file_uploader("Holdings CSV",type=["csv"],key="holdings_upload")
        issuer=st.text_input("Exact issuer label","AMZN",key="holdings_issuer")
        if holdings_file and mix:
            try:
                uploaded_holdings=governance.validate_holdings_csv(holdings_file.getvalue().decode("utf-8-sig"))
                exposure=governance.issuer_lookthrough(uploaded_holdings,mix["weights"],issuer)
                e1,e2,e3=st.columns(3)
                e1.metric("Documented exposure (%)",f"{exposure['lower_bound_pct']:.2f}")
                e2.metric("Conservative upper bound (%)",f"{exposure['upper_bound_pct']:.2f}")
                e3.metric("Portfolio holdings coverage (%)",f"{exposure['portfolio_coverage_pct']:.1f}")
                st.dataframe(pd.DataFrame(exposure["by_fund"]),hide_index=True,width="stretch")
                st.warning(exposure["status"]+". "+exposure["limitation"])
            except (ValueError,UnicodeDecodeError) as exc:
                st.error(str(exc))
        elif holdings_file:
            st.info("There is no eligible selected allocation to analyze. Resolve the mandate first.")
        else:
            st.info("Look-through exposure remains unresolved until you supply sourced holdings. This informational explorer does not change the committee gate.")

with stress_tab:
    st.info("The development scenarios below reproduce the original nominal engine. Current uncertainty-qualified verdicts and target stresses are in Mandate & uncertainty.")
    terminal_views.render_scenario_lab(result)

with ai_tab:
    st.subheader("Make the evidence reviewer earn its conclusion")
    if not result["ai_guard_errors"]:
        st.success("Completed Purdue review loaded and valid for these inputs. Its insufficient-evidence assessment remains a reason for committee review.")
    elif st.session_state.get("review"):
        st.warning("The archived review is retained, but does not pass acceptance for these inputs. Restore base or obtain a new scenario-specific review.")
    st.write("The AI interprets management's spending narrative and challenges the assumptions. Code computes the numbers. An unresolved Amazon concern requires review when the candidate holds the designated QQQ, ONEQ or VUG monitoring sleeves, even if the allocation passes. The completed base review is loaded automatically and checked against the active inputs. Changing inputs can invalidate it; it is not treated as clearance for a new scenario.")
    packet=result["ai_packet"]
    prompt=ai_review.build_prompt(packet)
    with st.expander("Exact prompt and evidence packet"):
        st.code(prompt,language="text")
    st.download_button("Download exact AI prompt",prompt,"ai-review-prompt.txt","text/plain")
    mode=st.radio("Access route",["Purdue API","Manual protocol"],horizontal=True)
    if mode=="Purdue API":
        st.link_button("Open Purdue GenAI Studio","https://genai.rcac.purdue.edu/")
        st.caption("Sign in, then Settings → Account → API Keys. The key stays in this app session; it is not saved in the evidence record.")
        api_key=st.text_input("API key (private)",type="password",value=os.environ.get("GENAI_API_KEY",""))
        if st.button("List my available models"):
            try:
                with st.spinner("Connecting securely to Purdue…"):
                    st.session_state["models"]=ai_review.available_models(api_key)
                st.success("Connected to Purdue. Choose a model below, then run the evidence review.")
            except ValueError as exc:
                st.session_state.pop("models",None)
                st.error(str(exc))
        models=st.session_state.get("models",[])
        model=st.selectbox("Model",models,index=models.index("gpt-oss:120b") if "gpt-oss:120b" in models else 0) if models else None
        st.caption("Evidence review v2: one assessment, two to four grounded claims, and exact source quotations. A rejected response stays in the record.")
        if st.button("Run evidence review",disabled=not model):
            try:
                with st.spinner("Reading the evidence with Purdue GenAI Studio…"):
                    store_review(ai_review.review_with_purdue(packet,model,api_key))
                st.rerun()
            except ValueError as exc:
                st.error(str(exc))
    else:
        st.caption("Use only when API access fails or is unavailable. Save the exact prompt, actual model output and your validation. This page does not manufacture an AI result.")
        failure=st.text_input("Actual access failure or limitation")
        manual_model=st.text_input("AI product and model you used")
        raw=st.text_area("Paste the complete JSON response",height=180)
        if st.button("Validate pasted response",disabled=not(raw and failure and manual_model)):
            store_review(ai_review.record_review(packet,raw,manual_model,"Manual protocol",failure))
            st.rerun()
    uploaded=st.file_uploader("Or reload an archived review",type=["json"])
    if uploaded and st.button("Load archived review"):
        try:
            record=json.loads(uploaded.getvalue())
            if not isinstance(record,dict):
                raise ValueError("Review must be an object.")
            store_review(record)
            st.rerun()
        except (ValueError,TypeError) as exc:
            st.error(str(exc))
    review=st.session_state.get("review")
    if review:
        parsed,errors=ai_review.validate_response(review.get("raw_response",""),packet)
        if errors:
            for error in errors:
                st.error(error)
        else:
            st.success("Structure, input fingerprint and exact quotations pass. Meaning still requires your review.")
        if parsed and not errors:
            st.markdown("**AI assessment:** " + parsed["assessment"].replace("_"," "))
            st.dataframe(pd.DataFrame(parsed["claims"]).rename(columns={"judgment":"Interpretation to challenge","evidence_id":"Evidence","quote":"Exact source wording"}),hide_index=True,width="stretch")
            st.markdown("**Counterargument:** " + parsed["counterargument"])
            st.markdown("**What it cannot establish:** " + parsed["limitation"])
        with st.expander("Original model output — retained verbatim"):
            st.code(review.get("raw_response",""),language="json")
        note=st.text_area("Your evidence challenge and validation: what did you check, disagree with or correct?",value=review.get("human_review_note",""),height=100,key="review_note_"+ai_review.digest(review.get("raw_response","")))
        if st.button("Save my review note to this session"):
            review["human_review_note"]=note
            st.rerun()
        st.download_button("Download complete review record",json.dumps(review,indent=2),"ai-review-record.json","application/json")
        history=st.session_state.get("review_history",[])
        if history:
            st.download_button("Download original and subsequent reviews",json.dumps({"disclosure":monitor.NOTICE,"reviews":history+[review]},indent=2),"ai-review-history.json","application/json")
            st.caption(f"{len(history)} earlier response(s) retained in this session; download before closing the app.")
        st.caption("Save the downloaded record in outputs for the final evidence bundle. Passing a text guard does not prove the AI is right.")
    for issue in result["ai_guard_errors"]:
        st.caption("Pending: " + issue)

with evidence_tab:
    dashboard.evidence_register(result)
    st.subheader("A dated, inspectable record")
    lineage=pd.DataFrame(governance.build_lineage(result))
    lineage["Source link"]=lineage["source"].map(lambda value:value if str(value).startswith(("http://","https://")) else None)
    chosen_classes=st.multiselect("Evidence classes",sorted(lineage["label"].unique()),default=sorted(lineage["label"].unique()),key="lineage_classes")
    st.dataframe(lineage[lineage["label"].isin(chosen_classes)],hide_index=True,width="stretch",column_config={"Source link":st.column_config.LinkColumn("Open source")})
    diagnostics=analytics.portfolio_diagnostics(p,settings)
    packet_text=governance.committee_packet(result,diagnostics)
    if experiment:
        packet_text += "\n" + reporting.experiment_markdown(experiment)
    st.download_button("Export committee decision packet (.md)",packet_text,"committee-decision-packet.md","text/markdown")
    with st.expander("Preview the committee packet"):
        st.markdown(packet_text)
    st.write("This is a historical integration rehearsal, not a replay of a strategy that existed at that time. Portfolio terms were approved after the archived price cutoff. Corporate assumptions use the earlier Project 1 snapshot.")
    evidence=json.loads((ROOT/"data/evidence.json").read_text(encoding="utf-8"))
    for item in evidence["items"]:
        st.markdown(f"**[{item['id']}]({item['source']})** · {item['published']} · {item['locator']}")
        st.caption(item["context"])
    st.markdown("**Numerical checks against the Amazon annual filing**")
    st.write("FY2025 operating cash flow: $139,514m; gross purchases of property and equipment: $131,819m; sale proceeds and incentives: $3,499m. Reported net capex is $128,320m and reported free cash flow is $11,194m. These do not equal the model's economic FCFF measure.")
    st.caption("Assistant filing reconciliation: December 2. Matt’s separate $200bn guidance source check, exact interpretation and screenshot were saved December 3; that check does not independently verify every historical line above.")
    st.markdown("**Still needed before final submission**")
    st.write("Fresh Capstone partner cold run · final launch-post review · videos with face visible · corrected transcripts/captions · final manifest and access checks. The policy, source check, Purdue challenge and locked $210bn test are recorded.")
    st.download_button("Download this scenario and all linked results",json.dumps(result,indent=2,allow_nan=False),"capstone-scenario.json","application/json")

st.divider()
st.caption("Original work reused: Amazon Project 1 operating model and Project 2 portfolio/CPI engine. Paper-pilot monitoring policy approved December 3; real funding remains on hold. A change in inputs invalidates an older AI review.")
