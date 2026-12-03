"""OpenAI Codex assisted. Educational purposes only; not investment advice.

Committee diagnostics reuse the engines. Public development scenarios are not
the student's fresh Locked Changed-Input Record.
"""
from __future__ import annotations
import copy
import math
import allocation
import corporate
import portfolio

NOTICE = "OpenAI Codex assisted. Educational purposes only; not investment advice."
CORPORATE_BASE = {"capex_2026":200000.0,"aws_growth":.24,"aws_predep_margin":.59}
CORPORATE_RANGES = {"capex_2026":(160000.,200000.,240000.),"aws_growth":(.16,.24,.32),"aws_predep_margin":(.52,.59,.66)}


def _sum_steps(steps, total_label):
    running, out = 0.0, []
    for index, (label, amount) in enumerate(steps):
        start = running
        running += amount
        out.append({"label":label,"amount":amount,"running_total":running,
                    "start":0.0 if index==0 else start,"end":running,
                    "kind":"total" if index==0 else ("increase" if amount>=0 else "decrease")})
    out.append({"label":total_label,"amount":running,"running_total":running,
                "start":0.0,"end":running,"kind":"total"})
    return out


def cash_bridge(company_result, year=None):
    """Reconcile CFO to economic FCFF and opening to closing cash, in USDm."""
    years = company_result.get("years",[])
    if not years:
        return {"valid":False,"reason":"No forecast rows available.","unit":"USD millions"}
    chosen = years[0] if year is None else next((r for r in years if r["year"]==year),None)
    if chosen is None:
        raise ValueError("Selected year is outside the forecast.")
    i = years.index(chosen)
    opening = (company_result.get("opening_balance_sheet") or corporate.opening(corporate.load()["history"])) if i==0 else years[i-1]["balance_sheet"]
    tax_adjustment = chosen["ebit"]-chosen["nopat"]-chosen["taxes"]
    fcff_steps = _sum_steps([
        ("Operating cash flow",chosen["cfo"]),
        ("Add financing interest",chosen["interest"]),
        ("Remove financing tax benefit",-tax_adjustment),
        ("Retain stock compensation as an economic cost",-chosen["sbc"]),
        ("Cash capital spending",-chosen["capex"]),
        ("Finance-lease investment",-chosen["finance_lease_additions"]),
    ],"Economic FCFF")
    cash_steps = _sum_steps([
        ("Opening cash",opening["cash"]),("Operating cash flow",chosen["cfo"]),
        ("Cash capital spending",-chosen["capex"]),("Debt repayments",-chosen["debt_repaid"]),
        ("Finance-lease principal",-chosen["lease_principal"]),
        ("Financing-obligation principal",-chosen["financing_principal"]),
        ("New borrowing",chosen["borrowing"]),
    ],"Closing cash")
    fcff_gap = fcff_steps[-1]["running_total"]-chosen["fcff"]
    cash_gap = cash_steps[-1]["running_total"]-chosen["balance_sheet"]["cash"]
    ratios = [{"year":r["year"],"cash_capex":r["capex"],"cfo":r["cfo"],
               "cash_after_capex":r["cfo"]-r["capex"],"cash_coverage":r["cfo"]/r["capex"] if r["capex"] else None,
               "capex_to_revenue_pct":100*r["capex"]/r["revenue"] if r["revenue"] else None,
               "fcff_margin_pct":100*r["fcff"]/r["revenue"] if r["revenue"] else None,
               "closing_cash":r["balance_sheet"]["cash"],"new_borrowing":r["borrowing"],
               "cash_floor":company_result["assumptions"]["cash_floor"],
               "closing_cash_headroom":r["balance_sheet"]["cash"]-company_result["assumptions"]["cash_floor"]} for r in years]
    return {"disclosure":NOTICE,"valid":bool(company_result.get("valid")) and abs(fcff_gap)<.01 and abs(cash_gap)<.01,
            "unit":"USD millions; ratios explicitly labeled","year":chosen["year"],
            "fcff_steps":fcff_steps,"cash_steps":cash_steps,"fcff":chosen["fcff"],
            "closing_cash":chosen["balance_sheet"]["cash"],"fcff_residual":fcff_gap,"cash_residual":cash_gap,
            "cash_after_capex":chosen["cfo"]-chosen["capex"],"annual_ratios":ratios,
            "statement_tables":statement_tables(company_result),
            "definition":"Cash after capex is CFO minus gross cash purchases, assuming no sale proceeds. Economic FCFF also removes stock-compensation addback and includes finance-lease investment; it is not Amazon's reported free cash flow."}


def statement_tables(company_result):
    """Complete modeled statements with computed totals, USD millions."""
    years=company_result.get("years",[])
    def rows(items):
        return [{"line":label,**{str(r["year"]):getter(r,i) for i,r in enumerate(years)}} for label,getter in items]
    income=rows([
        ("Revenue",lambda r,i:r["revenue"]),
        ("Operating income before PPE depreciation",lambda r,i:r["predep_income"]),
        ("PPE depreciation",lambda r,i:-r["depreciation"]),
        ("Operating profit (EBIT)",lambda r,i:r["ebit"]),
        ("Financing interest",lambda r,i:-r["interest"]),
        ("Pretax income",lambda r,i:r["pretax"]),
        ("Income tax",lambda r,i:-r["taxes"]),
        ("Net income",lambda r,i:r["net_income"]),
    ])
    labels={"cash":"Cash","securities":"Marketable securities","inventory":"Inventory","receivables":"Receivables",
            "ppe":"Property, plant and equipment","rou":"Right-of-use assets","goodwill":"Goodwill","other_assets":"Other assets",
            "trade_payables":"Trade payables","capex_payable":"Capital spending payables","operating_accruals":"Operating accruals",
            "unearned":"Unearned revenue","operating_leases":"Operating lease liabilities","debt":"Debt",
            "finance_leases":"Finance lease liabilities","financing_obligations":"Financing obligations","other_liabilities":"Other liabilities"}
    balance_items=[(labels[k],lambda r,i,k=k:r["balance_sheet"][k]) for k in corporate.ASSETS]
    balance_items.append(("TOTAL ASSETS",lambda r,i:sum(r["balance_sheet"][k] for k in corporate.ASSETS)))
    balance_items.extend((labels[k],lambda r,i,k=k:r["balance_sheet"][k]) for k in corporate.LIABS)
    balance_items.extend([
        ("TOTAL LIABILITIES",lambda r,i:sum(r["balance_sheet"][k] for k in corporate.LIABS)),
        ("Shareholders' equity",lambda r,i:r["balance_sheet"]["equity"]),
        ("TOTAL LIABILITIES AND EQUITY",lambda r,i:sum(r["balance_sheet"][k] for k in corporate.LIABS)+r["balance_sheet"]["equity"]),
        ("Accounting gap",lambda r,i:corporate.balance(r["balance_sheet"])),
    ])
    opening=company_result.get("opening_balance_sheet") or corporate.opening(corporate.load()["history"])
    cash=rows([
        ("Net income",lambda r,i:r["net_income"]),("PPE depreciation addback",lambda r,i:r["depreciation"]),
        ("Stock compensation addback",lambda r,i:r["sbc"]),("Operating working-capital movement",lambda r,i:-r["change_nwc"]),
        ("CASH FROM OPERATIONS",lambda r,i:r["cfo"]),("Cash capital spending",lambda r,i:-r["capex"]),
        ("CASH FROM INVESTING",lambda r,i:r["cfi"]),("New borrowing",lambda r,i:r["borrowing"]),
        ("Debt repayments",lambda r,i:-r["debt_repaid"]),("Finance-lease principal",lambda r,i:-r["lease_principal"]),
        ("Financing-obligation principal",lambda r,i:-r["financing_principal"]),("CASH FROM FINANCING",lambda r,i:r["cff"]),
        ("NET CHANGE IN CASH",lambda r,i:r["cfo"]+r["cfi"]+r["cff"]),
        ("Opening cash",lambda r,i:opening["cash"] if i==0 else years[i-1]["balance_sheet"]["cash"]),
        ("CLOSING CASH",lambda r,i:r["balance_sheet"]["cash"]),
    ])
    return {"income":income,"balance_sheet":rows(balance_items),"cash_flow":cash}


def capex_break_even(company_inputs=None, tolerance_usdm=.01):
    """Bounded real-engine solve for first-year coverage=1; not an optimal budget."""
    inputs = copy.deepcopy(CORPORATE_BASE if company_inputs is None else company_inputs)
    if set(inputs)!=set(CORPORATE_BASE):
        raise ValueError("Supply exactly the disclosed corporate controls.")
    if not math.isfinite(tolerance_usdm) or tolerance_usdm<=0:
        raise ValueError("A positive finite solver tolerance is required.")
    control=corporate.load()["controls"]["capex_2026"]
    low,high=float(control["min"]),float(control["max"])
    evaluations=0
    def evaluate(capex):
        nonlocal evaluations
        result=corporate.calculate(inputs | {"capex_2026":capex})
        evaluations+=1
        if not result["valid"]:
            return None
        row=result["years"][0]
        return row["cfo"]-row["capex"],row["cfo"]/row["capex"]
    left,right=evaluate(low),evaluate(high)
    out={"disclosure":NOTICE,"unit":"USD millions","bounds":[low,high],
         "held_fixed":{k:v for k,v in inputs.items() if k!="capex_2026"},
         "base_capex":inputs["capex_2026"],"root_capex":None,"residual_cash":None,
         "cash_coverage":None,"evaluations":evaluations,
         "interpretation":"First-forecast-year coverage boundary only. It does not establish an economically optimal budget, long-run returns or trade approval."}
    if left is None or right is None:
        return out | {"status":"invalid","reason":"Accounting or funding checks fail at a search boundary."}
    if left[0]*right[0]>0:
        return out | {"status":"not_bracketed","reason":"No coverage crossing within the disclosed capex range.","lower_cash_gap":left[0],"upper_cash_gap":right[0]}
    value,observed=low,left
    for _ in range(60):
        if abs(observed[0])<=tolerance_usdm:
            break
        value=(low+high)/2
        observed=evaluate(value)
        if observed is None:
            return out | {"status":"invalid","reason":"Accounting or funding checks fail during the search.","evaluations":evaluations}
        if left[0]*observed[0]<=0:
            high=value
        else:
            low,left=value,observed
    return out | {"status":"solved","reason":None,"root_capex":value,
                  "residual_cash":observed[0],"cash_coverage":observed[1],"evaluations":evaluations,
                  "change_from_selected_capex":value-inputs["capex_2026"]}


def _market(settings):
    data=allocation.estimates(settings["window"])
    sleeves=copy.deepcopy(data["sleeves"])
    sleeves[0]["return"]+=settings["qqq_shift"]/100
    for sleeve in sleeves:
        sleeve["reserve_eligible"]=sleeve["name"]=="BIL"
    cov=portfolio.build_covariance_matrix([s["volatility"] for s in sleeves],data["correlations"])
    return sleeves,data,cov


def measure_fixed_weights(weights, settings):
    """Keep base candidate; costs use the original equal-weight starting portfolio.

    This is an ex-ante stress comparison, not another trade from the base mix.
    """
    settings=copy.deepcopy(settings)
    if set(weights)!=set(allocation.FUNDS):
        raise ValueError("Fixed holdings must include exactly the mandate's fund universe.")
    signal=allocation.signal(settings["lag"])
    if signal is None:
        return {"valid":False,"verdict":"NOT EVALUABLE","rules":["No eligible CPI vintage"],"net":None,"risk":None,"weights":copy.deepcopy(weights)}
    sleeves,_,cov=_market(settings)
    ordered=[weights[s["name"]] for s in sleeves]
    gross=portfolio.portfolio_return(ordered,[s["return"] for s in sleeves])
    risk=portfolio.portfolio_volatility(ordered,cov)
    turnover=portfolio.one_way_turnover(ordered,portfolio.equal_weights(len(sleeves)))
    cost=turnover*settings["cost_bp"]/10000
    reserve=portfolio.reserve_eligible_weight(ordered,sleeves)
    floor=max(settings["reserve"],signal["floor"])/100
    net,failed=gross-cost,[]
    if not portfolio.meets_objective(net,settings["target"]/100): failed.append("First-year net return below objective")
    if risk>settings["vol_limit"]/100+portfolio.TOLERANCE: failed.append("Annual volatility above limit")
    if reserve<floor-portfolio.TOLERANCE: failed.append("BIL below effective reserve minimum")
    return {"valid":True,"weights":dict(zip([s["name"] for s in sleeves],ordered)),"gross":gross,"net":net,"risk":risk,
            "turnover":turnover,"cost":cost,"reserve":reserve,"floor":floor,"verdict":"FAIL" if failed else "PASS","rules":failed}


def portfolio_diagnostics(portfolio_result, settings):
    """Headroom, fixed-weight cost ceiling and Euler volatility attribution."""
    sleeves,data,cov=_market(settings)
    out={"disclosure":NOTICE,"names":[s["name"] for s in sleeves],"correlations":data["correlations"],
         "estimates":[{"fund":s["name"],"annual_return_pct":100*s["return"],"annual_volatility_pct":100*s["volatility"]} for s in sleeves],
         "return_count":data["return_count"],"risk_contributions":[],"headroom":None,
         "fixed_weight_cost_ceiling_bp":None,"cost_ceiling_note":"No eligible selected mix.",
         "scope":"Estimated covariance contributions are not issuer holdings or a maximum-loss forecast."}
    chosen=portfolio_result.get("results",{}).get("Constrained")
    if chosen is None:
        return out | {"status":"no_mix"}
    weights=[chosen["weights"][s["name"]] for s in sleeves]
    sigma=portfolio.portfolio_volatility(weights,cov)
    if sigma<=0:
        return out | {"status":"undefined_risk","reason":"Zero volatility makes risk shares undefined."}
    contributions=[]
    for i,sleeve in enumerate(sleeves):
        cov_with_portfolio=sum(cov[i][j]*weights[j] for j in range(len(weights)))
        component=weights[i]*cov_with_portfolio/sigma
        contributions.append({"fund":sleeve["name"],"weight_pct":100*weights[i],"component_volatility_pp":100*component,"share_of_variance_pct":100*component/sigma})
    headroom={"net_return_pp":100*chosen["net"]-settings["target"],"net_return_bp":10000*(chosen["net"]-settings["target"]/100),
              "volatility_pp":settings["vol_limit"]-100*chosen["risk"],"reserve_pp":100*(chosen["reserve"]-portfolio_result["floor"])}
    if chosen["turnover"]>0:
        ceiling=(chosen["gross"]-settings["target"]/100)/chosen["turnover"]*10000
        cost_note="The current weights fail the net-return target above this cost, holding estimates fixed. This is not the maximum cost at which some reoptimized mix could pass."
    else:
        ceiling=None
        cost_note="Zero turnover: switching cost does not affect this candidate's net estimate."
    hhi=sum(w*w for w in weights)
    return out | {"status":"valid","risk_contributions":contributions,"headroom":headroom,
                  "fixed_weight_cost_ceiling_bp":ceiling,"cost_ceiling_note":cost_note,
                  "remaining_cost_headroom_bp":None if ceiling is None else ceiling-settings["cost_bp"],
                  "attribution_residual_pp":sum(r["component_volatility_pp"] for r in contributions)-100*sigma,
                  "fund_weight_hhi":hhi,"effective_number_of_fund_positions":1/hhi,
                  "concentration_note":"Fund-weight HHI is position concentration only. It is not look-through issuer diversification. Correlation measures co-movement, not shared holdings."}


def compare_to_base(selected_result, base_result):
    """Signed changes; invalid scenarios are not ranked."""
    def company_summary(result):
        c=result["company_metrics"]
        return {"cash_capex_usdm":c["cash_capex"],"cfo_usdm":c["operating_cash_flow"],"cash_after_capex_usdm":c["cash_after_capex"],
                "coverage_times":c["cash_coverage"],"fcff_usdm":c["fcff"],"new_borrowing_usdm":c["additional_borrowing"],"final_year_fcff_usdm":c["final_year_fcff"]}
    old,new=company_summary(base_result),company_summary(selected_result)
    corp={key:{"base":old[key],"selected":new[key],"change":new[key]-old[key]} for key in old}
    a=base_result["portfolio"].get("results",{}).get("Constrained")
    b=selected_result["portfolio"].get("results",{}).get("Constrained")
    port=None if not(a and b) else {key:{"base":100*a[key],"selected":100*b[key],"change_pp":100*(b[key]-a[key])} for key in ["net","risk","reserve","turnover"]}
    weights=[] if not(a and b) else [{"fund":k,"base_pct":100*a["weights"][k],"selected_pct":100*b["weights"][k],"change_pp":100*(b["weights"][k]-a["weights"][k])} for k in a["weights"]]
    return {"disclosure":NOTICE,"corporate":corp,"corporate_valid":bool(selected_result["company_metrics"]["valid"]),
            "portfolio":port,"weights":weights,"largest_weight_change_pp":max((abs(w["change_pp"]) for w in weights),default=None),
            "base_gate":base_result["gate"]["new_allocation_status"],"selected_gate":selected_result["gate"]["new_allocation_status"],
            "note":"Signed changes from frozen base. No feasible selected mix means no portfolio comparison; invalid corporate scenarios are not ranked."}


def scenario_library():
    """Already-disclosed development scenarios, each reset independently to base."""
    settings0=copy.deepcopy(allocation.BASE)
    base=allocation.calculate(**settings0)
    base_mix=base["results"]["Constrained"]
    if not base_mix:
        raise ValueError("Base has no eligible mix; cannot compare fixed base holdings.")
    rows=[]
    for name,change in allocation.STRESSES.items():
        settings=settings0 | copy.deepcopy(change)
        recalculated=allocation.calculate(**settings)
        fixed=measure_fixed_weights(base_mix["weights"],settings)
        selected=recalculated.get("results",{}).get("Constrained")
        rows.append({"name":name,"changed_inputs":change,"settings":settings,"fixed_holdings":fixed,"reoptimized":selected,"stop":recalculated.get("stop"),
                     "largest_weight_change_pp":None if selected is None else max(100*abs(selected["weights"][f]-base_mix["weights"][f]) for f in base_mix["weights"]),
                     "fixed_net_change_pp":None if fixed["net"] is None else 100*(fixed["net"]-base_mix["net"]),
                     "reoptimized_net_change_pp":None if selected is None else 100*(selected["net"]-base_mix["net"])})
    company_rows=[]
    for driver,values in CORPORATE_RANGES.items():
        for label,value in zip(("Lower","Base","Higher"),values):
            inputs=copy.deepcopy(CORPORATE_BASE) | {driver:value}
            computed=corporate.calculate(inputs)
            first,last=computed["years"][0],computed["years"][-1]
            company_rows.append({"driver":driver,"level":label,"input":value,"input_unit":"USD millions" if driver=="capex_2026" else "decimal fraction",
                                 "inputs":inputs,"valid":computed["valid"],"coverage_times":first["cfo"]/first["capex"],
                                 "cash_after_capex_usdm":first["cfo"]-first["capex"],"first_year_fcff_usdm":first["fcff"],
                                 "final_year_fcff_usdm":last["fcff"],"new_borrowing_usdm":sum(r["borrowing"] for r in computed["years"]),
                                 "failed_checks":[c["name"] for c in computed["checks"] if not c["passed"]]})
    return {"disclosure":NOTICE,"label":"Pre-disclosed development scenarios; not the fresh Locked Changed-Input Record.",
            "portfolio":rows,"corporate":company_rows,"base_portfolio":base_mix,"base_settings":settings0,
            "comparison_note":"Fixed holdings keeps the base candidate; reoptimized allows the engine to adapt. Both use the original equal-weight starting allocation for costs. A reoptimized pass does not prove the original mix was resilient."}


if __name__=="__main__":
    print(NOTICE)
    print("Analytics are imported by the app. No fresh personal experiment is run here.")
