"""OpenAI Codex assisted. Educational purposes only; not investment advice.

Finance-facing views for the integrated capstone. Financial calculations belong
to analytics.py; this module only selects, formats and plots their results.
"""
from __future__ import annotations

import altair as alt
import pandas as pd
import streamlit as st

import analytics

NOTICE = "OpenAI Codex assisted. Educational purposes only; not investment advice."
TEAL = "#0e7490"
BLUE = "#2563eb"
AMBER = "#d97706"
RED = "#b91c1c"
GRAY = "#94a3b8"


def _number(value, precision=2, suffix=""):
    return "Not available" if value is None else f"{value:,.{precision}f}{suffix}"


def _billions(value, signed=False):
    if value is None:
        return "Not available"
    sign = "-" if value < 0 else ("+" if signed and value > 0 else "")
    return f"{sign}${abs(value) / 1000:,.2f}bn"


def _csv_download(frame, name, key, unit_note):
    text = "# " + NOTICE + "\n# " + unit_note + "\n" + frame.to_csv(index=False)
    st.download_button("Download this table", text, name, "text/csv", key=key)


def _waterfall(steps, title):
    frame = pd.DataFrame(steps)
    if not {"label", "start", "end", "kind"}.issubset(frame.columns):
        st.dataframe(frame, hide_index=True, width="stretch")
        st.caption(title + " · USD millions")
        return
    frame = frame.assign(start_bn=frame["start"] / 1000, end_bn=frame["end"] / 1000,
                         amount_bn=frame["amount"] / 1000)
    bars = alt.Chart(frame).mark_bar(cornerRadiusTopLeft=3, cornerRadiusTopRight=3).encode(
        x=alt.X("label:N", sort=list(frame["label"]), title=None,
                axis=alt.Axis(labelAngle=-25, labelLimit=155, labelFontSize=10)),
        y=alt.Y("start_bn:Q", title="USD billions", scale=alt.Scale(zero=True)),
        y2="end_bn:Q",
        color=alt.Color("kind:N", title=None,
                        scale=alt.Scale(domain=["total", "increase", "decrease"],
                                        range=[TEAL, BLUE, AMBER]),
                        legend=alt.Legend(orient="bottom")),
        tooltip=[alt.Tooltip("label:N", title="Line"),
                 alt.Tooltip("amount_bn:Q", title="Change / total ($bn)", format=",.3f"),
                 alt.Tooltip("end_bn:Q", title="Ending level ($bn)", format=",.3f")],
    ).properties(height=310, title=title)
    zero = alt.Chart(pd.DataFrame({"zero": [0]})).mark_rule(color="#64748b").encode(y="zero:Q")
    st.altair_chart(bars + zero, width="stretch")


@st.cache_data(show_spinner=False)
def _scenario_library():
    return analytics.scenario_library()


@st.cache_data(show_spinner=False)
def _break_even(company_inputs):
    return analytics.capex_break_even(company_inputs)


def render_base_comparison(result, base_result):
    """Pinned original base versus the selected sidebar scenario."""
    comparison = analytics.compare_to_base(result, base_result)
    st.subheader("What changed from the original case?")
    st.caption("Pinned comparison to the original archived base. Changes use the same units and full linked calculations; restoring base returns every difference to zero.")
    cash = comparison["corporate"]
    columns = st.columns(3)
    columns[0].metric("2026 cash after capex", _billions(cash["cash_after_capex_usdm"]["selected"]),
                      _billions(cash["cash_after_capex_usdm"]["change"], signed=True) + " vs base")
    columns[1].metric("2026 FCFF", _billions(cash["fcff_usdm"]["selected"]),
                      _billions(cash["fcff_usdm"]["change"], signed=True) + " vs base")
    columns[2].metric("Cash coverage", _number(cash["coverage_times"]["selected"], 3, "×"),
                      f"{cash['coverage_times']['change']:+.3f}× vs base")
    labels = {
        "cash_capex_usdm": "Cash capital spending ($bn)", "cfo_usdm": "Operating cash flow ($bn)",
        "cash_after_capex_usdm": "Cash after capex ($bn)", "fcff_usdm": "FCFF ($bn)",
        "new_borrowing_usdm": "Five-year new borrowing ($bn)",
        "final_year_fcff_usdm": "Final-year FCFF ($bn)", "coverage_times": "Cash coverage (×)",
    }
    rows = []
    for field, label in labels.items():
        entry = cash[field]
        scale = 1 if field == "coverage_times" else 1000
        rows.append({"Measure": label, "Original base": entry["base"] / scale,
                     "Selected scenario": entry["selected"] / scale, "Signed change": entry["change"] / scale})
    with st.expander("See exact base-to-selected changes"):
        st.dataframe(pd.DataFrame(rows).style.format({"Original base": "{:,.3f}",
                     "Selected scenario": "{:,.3f}", "Signed change": "{:+,.3f}"}),
                     hide_index=True, width="stretch")
        portfolio_change = comparison.get("portfolio")
        if portfolio_change:
            portfolio_rows = [{"Measure": label, "Original base (%)": portfolio_change[key]["base"],
                               "Selected (%)": portfolio_change[key]["selected"],
                               "Change (percentage points)": portfolio_change[key]["change_pp"]}
                              for key, label in [("net", "Net return estimate"), ("risk", "Annual volatility"),
                                                 ("reserve", "BIL reserve"), ("turnover", "One-way turnover")]]
            st.dataframe(pd.DataFrame(portfolio_rows).style.format(precision=3), hide_index=True, width="stretch")
            st.dataframe(pd.DataFrame(comparison["weights"]).rename(columns={
                "fund": "Fund", "base_pct": "Base (%)", "selected_pct": "Selected (%)", "change_pp": "Change (pp)"
            }).style.format(precision=2), hide_index=True, width="stretch")
            st.caption(f"Largest absolute fund-weight change: {comparison['largest_weight_change_pp']:.2f} percentage points.")
        else:
            st.warning("At least one case has no eligible portfolio. No portfolio change is presented as a valid result.")
        st.caption(comparison.get("note", "Corporate assumptions change the review gate; they do not fabricate ETF returns."))


def render_cash_flow(result):
    """Annual cash bridges, capital ratios, full statement detail and checks."""
    company = result["company"]
    st.subheader("Cash generation, investment and funding")
    st.caption("Selected sidebar scenario · forecast amounts in USD billions. These projections are based on the archived Amazon operating model, not current guidance.")
    years = [row["year"] for row in company["years"]]
    year = st.selectbox("Year to reconcile", years, key="pro_cash_year")
    bridge = analytics.cash_bridge(company, year=year)
    if not bridge["valid"]:
        st.error("This corporate result fails its accounting or funding checks. Treat the following detail as diagnostic only.")
    one, two, three = st.columns(3)
    one.metric(f"{year} cash after capex", _billions(bridge["cash_after_capex"]))
    two.metric(f"{year} economic FCFF", _billions(bridge["fcff"]))
    three.metric(f"{year} closing cash", _billions(bridge["closing_cash"]))
    st.write("Cash after capex measures cash operations less cash purchases. Economic FCFF also retains stock compensation as an economic cost, includes finance-lease investment and removes the financing tax effect. Neither number is a measured return on AI spending.")
    left, right = st.columns(2)
    with left:
        _waterfall(bridge["fcff_steps"], "Operating cash flow → economic FCFF")
    with right:
        _waterfall(bridge["cash_steps"], "Opening cash → closing cash")
    st.caption(bridge.get("definition", "Every bar comes from the linked operating engine. Total bars anchor at zero."))
    with st.expander("Bridge arithmetic and residuals"):
        st.dataframe(pd.DataFrame(bridge["fcff_steps"]), hide_index=True, width="stretch")
        st.dataframe(pd.DataFrame(bridge["cash_steps"]), hide_index=True, width="stretch")
        st.caption(f"Residuals, USD millions: FCFF {bridge['fcff_residual']:,.8f}; closing cash {bridge['cash_residual']:,.8f}. A residual near zero reconciles arithmetic; it does not validate the forecast assumptions.")

    st.markdown("#### Does the capital cycle improve?")
    annual = pd.DataFrame(bridge["annual_ratios"])
    annual["Year"] = annual["year"].astype(str)
    left, right = st.columns(2)
    with left:
        coverage = alt.Chart(annual).mark_line(point=True, strokeWidth=3, color=TEAL).encode(
            x=alt.X("Year:O", title=None), y=alt.Y("cash_coverage:Q", title="CFO / cash capex (times)", scale=alt.Scale(zero=True)),
            tooltip=["Year", alt.Tooltip("cash_coverage:Q", title="Coverage (×)", format=".3f")])
        threshold = alt.Chart(pd.DataFrame({"coverage": [1.0]})).mark_rule(color=AMBER, strokeDash=[6, 4]).encode(y="coverage:Q")
        st.altair_chart((coverage + threshold).properties(height=250), width="stretch")
        st.caption("Dashed line: operating cash flow exactly funds that year's cash spending. Below it, existing cash or financing must bridge the gap.")
    with right:
        cash_rows = [{"Year": str(row["year"]), "Measure": "Closing cash", "USD billions": row["closing_cash"] / 1000} for row in bridge["annual_ratios"]]
        for row in bridge["annual_ratios"]:
            floor = row.get("cash_floor", company["assumptions"]["cash_floor"])
            cash_rows.append({"Year": str(row["year"]), "Measure": "Model cash floor", "USD billions": floor / 1000})
        chart = alt.Chart(pd.DataFrame(cash_rows)).mark_line(point=True, strokeWidth=3).encode(
            x=alt.X("Year:O", title=None), y=alt.Y("USD billions:Q", scale=alt.Scale(zero=True)),
            color=alt.Color("Measure:N", scale=alt.Scale(domain=["Closing cash", "Model cash floor"], range=[TEAL, AMBER]), legend=alt.Legend(orient="bottom")),
            tooltip=["Year", "Measure", alt.Tooltip("USD billions:Q", format=",.2f")]).properties(height=250)
        st.altair_chart(chart, width="stretch")
        st.caption("A negative cash-after-capex year can coexist with a funded cash floor. New borrowing is modeled, not committed lender capacity.")

    ratio_table = annual[["year", "cash_coverage", "capex_to_revenue_pct", "fcff_margin_pct"]].rename(columns={
        "year": "Year", "cash_coverage": "Cash coverage (×)", "capex_to_revenue_pct": "Cash capex / revenue (%)", "fcff_margin_pct": "FCFF / revenue (%)"})
    st.dataframe(ratio_table.style.format({"Cash coverage (×)": "{:.3f}", "Cash capex / revenue (%)": "{:.2f}", "FCFF / revenue (%)": "{:.2f}"}), hide_index=True, width="stretch")

    st.markdown("#### Open the linked statement detail")
    statement = st.radio("Statement", ["Income statement", "Balance sheet", "Cash flow"], horizontal=True, key="pro_statement")
    if hasattr(analytics, "statement_tables"):
        tables = analytics.statement_tables(company)
        key = {"Income statement": "income", "Balance sheet": "balance_sheet", "Cash flow": "cash_flow"}[statement]
        table = pd.DataFrame(tables[key]).set_index("line")
    else:
        fields = {
            "Income statement": {"revenue": "Revenue", "predep_income": "Income before PPE depreciation", "depreciation": "PPE depreciation", "ebit": "Operating income", "interest": "Interest expense", "pretax": "Pretax income", "taxes": "Income tax", "net_income": "Net income"},
            "Cash flow": {"net_income": "Net income", "depreciation": "PPE depreciation", "sbc": "Stock compensation", "change_nwc": "Working-capital change", "cfo": "Operating cash flow", "cfi": "Investing cash flow", "cff": "Financing cash flow", "borrowing": "New borrowing", "debt_repaid": "Debt repayments", "lease_principal": "Finance-lease principal", "financing_principal": "Financing-obligation principal", "fcff": "Economic FCFF"},
        }
        if statement == "Balance sheet":
            table = pd.DataFrame({str(row["year"]): row["balance_sheet"] for row in company["years"]})
            table.index = [str(label).replace("_", " ").title() for label in table.index]
        else:
            table = pd.DataFrame({str(row["year"]): {label: row[field] for field, label in fields[statement].items()} for row in company["years"]})
    table = table / 1000
    st.dataframe(table.style.format("{:,.2f}"), width="stretch")
    st.caption("USD billions. Expense rows are shown as positive amounts unless the statement's source line is already signed. Negative cash flows remain negative.")
    _csv_download(table.reset_index(), "amazon-statement-detail.csv", "pro_statement_csv", "Selected scenario; amounts in USD billions; " + statement)
    with st.expander("Accounting and funding checks"):
        st.dataframe(pd.DataFrame(company["checks"]), hide_index=True, width="stretch")


def render_portfolio_risk(result):
    """Risk budgets, constraint cushions and correlations from current estimates."""
    details = analytics.portfolio_diagnostics(result["portfolio"], result["portfolio_settings"])
    st.subheader("How much room does the portfolio really have?")
    st.caption("Selected portfolio and estimation window. Expected returns and risks remain historical estimates; these are not realized performance results.")
    headroom = details.get("headroom")
    if headroom:
        cols = st.columns(4)
        cols[0].metric("Net return above target", _number(headroom["net_return_bp"], 3, " bp"))
        cols[1].metric("Risk-limit headroom", _number(headroom["volatility_pp"], 3, " pp"))
        cols[2].metric("BIL above effective floor", _number(headroom["reserve_pp"], 2, " pp"))
        cols[3].metric("Fixed-mix cost ceiling", _number(details.get("fixed_weight_cost_ceiling_bp"), 2, " bp"))
        st.caption("bp = basis points; 100 bp = one percentage point. A positive cushion is distance from a constraint, not a confidence interval.")
        st.info(details.get("cost_ceiling_note", "The cost ceiling holds the selected weights fixed. It is not a prediction of which allocation a reoptimized run would select."))
        remaining = details.get("remaining_cost_headroom_bp")
        if remaining is not None:
            st.write(f"Extra switching cost this exact mix can absorb before losing its return pass: **{remaining:,.3f} bp per dollar switched**.")
    else:
        st.warning("There is no eligible selected portfolio. Its constraint cushions and risk attribution are unavailable; fund estimates remain inspectable below.")

    contributions = pd.DataFrame(details.get("risk_contributions", []))
    if not contributions.empty:
        st.markdown("#### Capital weights and risk weights are different")
        left, right = st.columns(2)
        with left:
            melted = contributions.melt(id_vars=["fund"], value_vars=["weight_pct", "share_of_variance_pct"], var_name="Measure", value_name="Percent")
            melted["Measure"] = melted["Measure"].map({"weight_pct": "Capital weight", "share_of_variance_pct": "Variance contribution"})
            chart = alt.Chart(melted).mark_bar(cornerRadiusEnd=3).encode(
                x=alt.X("Percent:Q", title="Percent"), y=alt.Y("fund:N", title=None, sort=list(contributions["fund"])), yOffset="Measure:N",
                color=alt.Color("Measure:N", scale=alt.Scale(domain=["Capital weight", "Variance contribution"], range=[GRAY, TEAL]), legend=alt.Legend(orient="bottom")),
                tooltip=[alt.Tooltip("fund:N", title="Fund"), "Measure", alt.Tooltip("Percent:Q", format=".2f")]).properties(height=290)
            st.altair_chart(chart, width="stretch")
        with right:
            st.dataframe(contributions.rename(columns={"fund": "Fund", "weight_pct": "Capital (%)", "component_volatility_pp": "Volatility contribution (pp)", "share_of_variance_pct": "Variance share (%)"}).style.format(precision=3), hide_index=True, width="stretch")
            st.caption("Component volatility = weight × covariance with the portfolio ÷ portfolio volatility. Contributions sum to total volatility. Negative contributions, if present, indicate a diversifying covariance contribution; they are not guaranteed protection.")
            st.caption(f"Attribution reconciliation residual: {details.get('attribution_residual_pp', 0):.8f} percentage points.")
        count = details.get("effective_number_of_fund_positions")
        if count is not None:
            st.write(f"Weight-only effective number of fund positions: **{count:.2f}**.")
        st.caption(details.get("concentration_note", "A fund-count measure does not look through ETF holdings and does not establish issuer diversification."))

    st.markdown("#### Inspect the assumptions behind the risk estimate")
    left, right = st.columns([1, 1.15])
    with left:
        estimates = pd.DataFrame(details["estimates"]).rename(columns={"fund": "Fund", "annual_return_pct": "Annual return estimate (%)", "annual_volatility_pct": "Annual volatility estimate (%)"})
        st.dataframe(estimates.style.format(precision=3), hide_index=True, width="stretch")
        st.caption(f"{details['return_count']} common monthly return observations. Arithmetic mean × 12; sample standard deviation × √12. The current QQQ estimate adjustment, if any, belongs to the selected settings.")
    with right:
        names = details["names"]
        corr = [{"Row": a, "Column": b, "Correlation": details["correlations"][i][j]} for i, a in enumerate(names) for j, b in enumerate(names)]
        frame = pd.DataFrame(corr)
        heat = alt.Chart(frame).mark_rect().encode(
            x=alt.X("Column:N", sort=names, title=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("Row:N", sort=names, title=None),
            color=alt.Color("Correlation:Q", scale=alt.Scale(domain=[-1, 0, 1], range=["#b45309", "#f8fafc", TEAL]), legend=alt.Legend(orient="bottom")),
            tooltip=["Row", "Column", alt.Tooltip("Correlation:Q", format=".3f")])
        labels = alt.Chart(frame).mark_text(fontSize=12).encode(
            x=alt.X("Column:N", sort=names), y=alt.Y("Row:N", sort=names), text=alt.Text("Correlation:Q", format=".2f"),
            color=alt.condition("abs(datum.Correlation) > 0.65", alt.value("white"), alt.value("#0f172a")))
        st.altair_chart((heat + labels).properties(height=290), width="stretch")
    st.caption(details.get("scope", "These estimates describe the saved sample. They are not a prediction of future correlations."))


def render_scenario_lab(result):
    """Boundary search plus disclosed development scenarios and reoptimization."""
    st.subheader("What would change the decision?")
    st.caption("Research laboratory · The cases below are disclosed development scenarios. They are not a fresh locked prediction, a probabilistic forecast or a current recommendation.")
    st.markdown("#### Find the cash-coverage boundary")
    boundary = _break_even(result["company_inputs"])
    if boundary["status"] == "solved":
        cols = st.columns(3)
        cols[0].metric("Selected 2026 cash spending", _billions(boundary["base_capex"]))
        cols[1].metric("Spending at 1.00× coverage", _billions(boundary["root_capex"]))
        cols[2].metric("Boundary minus selected", _billions(boundary["change_from_selected_capex"], signed=True))
        st.write(boundary.get("interpretation", "This is the cash capex level at which the linked first-year operating cash flow exactly funds cash spending, with other selected assumptions fixed."))
        st.caption("The full corporate engine is rerun during the search, including depreciation and taxes. This is a cash-funding boundary, not an estimate of AI return on investment or a spending recommendation.")
    else:
        st.warning(boundary.get("reason", "No valid cash-coverage crossing was found inside the disclosed bounds."))
    with st.expander("Boundary assumptions and numerical check"):
        st.json(boundary)

    with st.spinner("Calculating the disclosed development scenarios…"):
        library = _scenario_library()
    st.markdown("#### Change one corporate assumption at a time")
    st.caption("This grid resets to the original archived base for every case. It does not inherit changed sidebar inputs. Lower / base / higher are input levels, not probabilities.")
    corporate = pd.DataFrame(library["corporate"])
    drivers = list(dict.fromkeys(corporate["driver"]))
    driver_names = {"capex_2026": "Cash capital spending", "aws_growth": "AWS revenue growth", "aws_predep_margin": "AWS pre-depreciation margin"}
    driver = st.selectbox("Driver to inspect", drivers, format_func=lambda x: driver_names.get(x, x), key="pro_stress_driver")
    selected = corporate[corporate["driver"] == driver].copy()
    if driver == "capex_2026":
        selected["Input"] = selected["input"].map(lambda value: f"${value / 1000:.0f}bn")
    elif driver in ("aws_growth", "aws_predep_margin"):
        selected["Input"] = selected["input"].map(lambda value: f"{value:.1%}")
    else:
        selected["Input"] = selected["input"].astype(str) + " " + selected["input_unit"].astype(str)
    valid = selected[selected["valid"] == True].copy()
    if len(valid) != len(selected):
        st.warning("At least one corporate case fails accounting or funding checks. Its result is retained as invalid and excluded from comparison charts.")
    if not valid.empty:
        left, right = st.columns(2)
        with left:
            chart = alt.Chart(valid).mark_bar(color=TEAL, cornerRadiusTopLeft=4, cornerRadiusTopRight=4).encode(
                x=alt.X("level:N", sort=["Lower", "Base", "Higher"], title="Input level"),
                y=alt.Y("coverage_times:Q", title="Cash coverage (times)", scale=alt.Scale(zero=True)),
                tooltip=["level", "Input", alt.Tooltip("coverage_times:Q", title="Coverage", format=".3f")])
            threshold = alt.Chart(pd.DataFrame({"coverage": [1]})).mark_rule(color=AMBER, strokeDash=[6, 4]).encode(y="coverage:Q")
            st.altair_chart((chart + threshold).properties(height=250), width="stretch")
        with right:
            fcff = valid.assign(first_year_fcff_bn=valid["first_year_fcff_usdm"] / 1000,
                                final_year_fcff_bn=valid["final_year_fcff_usdm"] / 1000)
            fcff = fcff.melt(id_vars=["level", "Input"], value_vars=["first_year_fcff_bn", "final_year_fcff_bn"], var_name="Period", value_name="FCFF ($bn)")
            fcff["Period"] = fcff["Period"].map({"first_year_fcff_bn": "First forecast year", "final_year_fcff_bn": "Final forecast year"})
            chart = alt.Chart(fcff).mark_bar().encode(
                x=alt.X("level:N", sort=["Lower", "Base", "Higher"], title="Input level"), xOffset="Period:N",
                y=alt.Y("FCFF ($bn):Q", title="FCFF (USD billions)"),
                color=alt.Color("Period:N", scale=alt.Scale(range=[TEAL, GRAY]), legend=alt.Legend(orient="bottom")),
                tooltip=["level", "Input", "Period", alt.Tooltip("FCFF ($bn):Q", format=",.2f")]).properties(height=250)
            st.altair_chart(chart, width="stretch")
    display = selected[["level", "Input", "valid", "coverage_times", "cash_after_capex_usdm", "first_year_fcff_usdm", "final_year_fcff_usdm", "new_borrowing_usdm"]].copy()
    for field in ["cash_after_capex_usdm", "first_year_fcff_usdm", "final_year_fcff_usdm", "new_borrowing_usdm"]:
        display[field] = display[field] / 1000
    display = display.rename(columns={"level": "Level", "valid": "Valid", "coverage_times": "Coverage (×)",
        "cash_after_capex_usdm": "Cash after capex ($bn)", "first_year_fcff_usdm": "First-year FCFF ($bn)",
        "final_year_fcff_usdm": "Final-year FCFF ($bn)", "new_borrowing_usdm": "Five-year borrowing ($bn)"})
    st.dataframe(display.style.format(precision=3), hide_index=True, width="stretch")

    st.markdown("#### Separate market exposure from optimizer reaction")
    st.write("A stress can hurt the original candidate allocation even when a newly optimized mix looks acceptable. Compare both answers under the same changed inputs, with both cost calculations starting from the disclosed equal-weight holdings.")
    stress_cases = library["portfolio"]
    case_names = [item["name"] for item in stress_cases]
    case_name = st.selectbox("Portfolio stress", case_names, key="pro_portfolio_stress")
    case = next(item for item in stress_cases if item["name"] == case_name)
    st.caption(library.get("comparison_note", "All other settings reset to the original base; costs are measured against the disclosed starting portfolio."))
    st.write("Changed inputs:")
    st.json(case["changed_inputs"])
    rows = []
    for label, item in [("Keep original base weights", case.get("fixed_holdings")), ("Reoptimize under this stress", case.get("reoptimized"))]:
        if not item or item.get("net") is None or item.get("risk") is None:
            rows.append({"Response": label, "Net estimate (%)": None, "Annual volatility (%)": None,
                         "BIL (%)": None, "One-way turnover (%)": None, "Verdict": "NOT EVALUABLE / NO MIX", "Rule": case.get("stop") or "Input or mandate prevents a valid result"})
        else:
            rows.append({"Response": label, "Net estimate (%)": 100 * item["net"], "Annual volatility (%)": 100 * item["risk"],
                         "BIL (%)": 100 * item["reserve"], "One-way turnover (%)": 100 * item["turnover"],
                         "Verdict": item["verdict"], "Rule": "; ".join(item.get("rules", [])) or "Passes tested mandate rules"})
    st.dataframe(pd.DataFrame(rows).style.format(precision=3, na_rep="Not available"), hide_index=True, width="stretch")
    cols = st.columns(3)
    cols[0].metric("Fixed-weight net change", _number(case.get("fixed_net_change_pp"), 3, " pp"))
    cols[1].metric("Reoptimized net change", _number(case.get("reoptimized_net_change_pp"), 3, " pp"))
    cols[2].metric("Largest weight change", _number(case.get("largest_weight_change_pp"), 1, " pp"))
    fixed, optimized = case.get("fixed_holdings"), case.get("reoptimized")
    if fixed and optimized and fixed.get("weights") and optimized.get("weights"):
        weight_rows = []
        for label, item in [("Original base weights", fixed), ("Reoptimized", optimized)]:
            weights = item["weights"]
            if isinstance(weights, dict):
                weight_rows.extend({"Fund": name, "Case": label, "Weight (%)": 100 * weight} for name, weight in weights.items())
        if weight_rows:
            chart = alt.Chart(pd.DataFrame(weight_rows)).mark_bar(cornerRadiusEnd=3).encode(
                x=alt.X("Weight (%):Q", scale=alt.Scale(domain=[0, 100])), y=alt.Y("Fund:N", title=None), yOffset="Case:N",
                color=alt.Color("Case:N", scale=alt.Scale(domain=["Original base weights", "Reoptimized"], range=[GRAY, TEAL]), legend=alt.Legend(orient="bottom")),
                tooltip=["Fund", "Case", alt.Tooltip("Weight (%):Q", format=".1f")]).properties(height=285)
            st.altair_chart(chart, width="stretch")
    st.caption("Reoptimization is conditional on the stressed estimates; it is not evidence that those estimates will occur. A missing or invalid mix remains missing. Turnover uses the inherited equal-weight starting portfolio, not an undisclosed extra round of trading.")

    with st.expander("Read every portfolio stress side by side"):
        rows = []
        for item in stress_cases:
            fixed, optimal = item.get("fixed_holdings"), item.get("reoptimized")
            rows.append({"Scenario": item["name"], "Fixed-weight verdict": fixed.get("verdict", "Not available") if fixed else "Not available",
                         "Fixed net (%)": fixed["net"] * 100 if fixed and fixed.get("net") is not None else None,
                         "Reoptimized verdict": optimal.get("verdict", "No mix") if optimal else "No mix",
                         "Reoptimized net (%)": optimal["net"] * 100 if optimal else None,
                         "Largest weight move (pp)": item.get("largest_weight_change_pp")})
        summary = pd.DataFrame(rows)
        st.dataframe(summary.style.format(precision=3, na_rep="Not available"), hide_index=True, width="stretch")
        _csv_download(summary, "portfolio-development-stresses.csv", "pro_stress_csv", "Public development scenarios; not a locked human prediction; percent and percentage-point columns as labeled")


if __name__ == "__main__":
    print(NOTICE)
    print("These views are imported by app.py; run the Streamlit app to use them.")
