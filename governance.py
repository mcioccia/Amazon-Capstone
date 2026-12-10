"""OpenAI Codex assisted. Educational purposes only; not investment advice.

Evidence lineage, decision exports and optional dated holdings inspection.
No function guesses holdings or treats a correlation as issuer overlap.
"""
from __future__ import annotations
import csv
import hashlib
import io
import json
import math
from datetime import date
from pathlib import Path
from urllib.parse import urlparse
import allocation
import monitor

ROOT = Path(__file__).resolve().parent
AI_DISCLOSURE = "**AI use:** I used OpenAI Codex to help build the system and prepare this export. The analysis and final decision are mine; unresolved evidence is identified below."
EDUCATION_DISCLOSURE = "**Educational purposes only. Not financial or investment advice.**"
HOLDING_COLUMNS = ["fund", "issuer", "weight_pct", "as_of", "source"]
MANDATE_SOURCE = "https://github.com/mcioccia/Amazon-Project-2/blob/main/docs/mandate.md"


def _load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def _display(value):
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, float):
        return f"{value:,.6f}".rstrip("0").rstrip(".")
    if isinstance(value, int):
        return f"{value:,}"
    if isinstance(value, list):
        return "; ".join(_display(x) for x in value)
    return str(value)


def build_lineage(result):
    """Display-ready provenance for supplied results, without running a scenario.

    Missing download dates remain unknown. An assistant source-page check is
    not the original download and not an independent student source check.
    """
    amazon = _load("amazon-inputs.json")
    ledger = _load("portfolio-source-ledger.json")
    evidence = _load("evidence.json")
    rows = []
    def add(name, value, unit, label, source, period, cutoff, download, check, limitation):
        rows.append(dict(input=name, value=_display(value), unit=unit, label=label,
                         source=source, period=period, cutoff=cutoff, download=download,
                         check=check, limitation=limitation))
    corporate_cutoff = result.get("corporate_information_cutoff", amazon["information_cutoff"])
    monitor_cutoff = result.get("monitor_snapshot", monitor.MONITOR_DATE)
    corporate_download = "Original download not recorded; assistant source-page check " + evidence["checked_on"]
    h = amazon["history"]
    for key, name in [("revenue","Reported revenue"),("cfo","Reported operating cash flow"),
                       ("cash_capex","Reported gross PP&E purchases"),("capex_proceeds","Reported PP&E proceeds and incentives"),
                       ("cash","Opening cash"),("ppe","Opening PP&E"),("equity","Opening shareholders' equity")]:
        add(name, h[key], "USD millions", "history", amazon["sources"]["history"],
            "FY"+str(h["year"]), corporate_cutoff, corporate_download,
            "Copied Project 1 archive; cash-flow definitions reconciled in automated checks",
            "Student's independent filing check remains separate; historical, not current.")
    add("Management investment outlook anchor",amazon["assumptions"]["capex_2026"],"USD millions","guidance anchor",
        amazon["sources"]["guidance"],"2026 outlook published 2026-02-05",corporate_cutoff,corporate_download,
        "Assistant source check Dec 2; Matt amount comparison and screenshot Dec 3",
        "Not disclosed AI-only investment. Mapping to cash purchases is a model judgment.")
    controls = amazon["controls"]
    active = result["company_inputs"]
    for key in ("capex_2026","aws_growth","aws_predep_margin"):
        percent = key != "capex_2026"
        add(controls[key]["label"],active[key]*100 if percent else active[key],"percent" if percent else "USD millions",
            "judgment",amazon["sources"]["guidance"],"2026 starting assumption; projected through 2030",
            corporate_cutoff,corporate_download,"Bounded input; linked accounts recompute",controls[key]["basis"])
    assumptions = result["company"]["assumptions"]
    for key, name, unit, limitation in [
        ("asset_life","New PP&E useful life","years","Depreciation convention, not proof of realized economic life."),
        ("cash_floor","Amazon cash floor","USD millions","Analyst minimum cash judgment, not a legal covenant."),
        ("borrowing_ceiling","Additional borrowing ceiling","USD millions","An assumed funding ceiling, not committed capacity."),
        ("capex_path","Cash capex path before capacity scaling","multiples of first-year capex","Later capex also changes with modeled AWS demand; not management guidance."),
        ("capacity_elasticity","AWS-capacity investment elasticity","elasticity","Inherited analyst linkage; not an estimated causal effect."),
    ]:
        add(name,assumptions[key],unit,"judgment","reused/project1/inputs.json","2026–2030",corporate_cutoff,
            "Inherited Project 1 archive", "Used in linked model",limitation)
    for fund in ledger["funds"]:
        info=ledger["files"]["prices.csv"]
        add(fund["ticker"]+" adjusted prices",info["transform"],info["unit"],"history",fund["source_page"],
            info["period"],monitor_cutoff,fund["downloaded_at"],"Frozen file hash checked before model run",
            "Adjusted prices can be revised. The archive is not evidence of a live historical strategy.")
    settings=result["portfolio_settings"]
    revised = "uncertainty" in result
    mandate_source = "https://github.com/mcioccia/Amazon-Capstone/blob/main/docs/mandate.md" if revised else MANDATE_SOURCE
    for key,name,unit,limitation in [
        ("target","Net return objective","percent per year","Sample-derived target; expected return is an estimate, not a promise."),
        ("vol_limit","Annual volatility ceiling","percent annualized","Standard deviation limit, not a maximum-loss guarantee."),
        ("reserve","BIL minimum before CPI rule","percent of portfolio","The archived CPI rule can raise this minimum."),
        ("cost_bp","Switching cost","basis points per dollar switched","Deducted once from first-year return using one-way turnover; realized costs may differ."),
        ("window","Estimation window","monthly returns","Changing the window changes mean and covariance estimates."),
        ("qqq_shift","QQQ return-estimate adjustment","percentage points per year","Scenario judgment applied to the historical annualized mean."),
        ("lag","CPI-vintage delay","calendar days","Only eligible archived vintages are used; missing vintages stop the search."),
    ]:
        if revised and key == "target":
            limitation = "Approved 3% real goal; 2.5% labelled planning inflation converts to 5.575% nominal. Annual arithmetic screen does not prove five-year compounded performance."
        add(name,settings[key],unit,"judgment / policy",mandate_source,
            "Five-year horizon; one-year paper pilot; annual rebalance" if revised else "One-year paper pilot; annual rebalance",monitor_cutoff,"Mandate documented after the historical price cutoff",
            "Active control value from this exported result",limitation)
    p=result["portfolio"]
    sig=p.get("signal")
    if sig:
        add("CPIAUCSL twelve-month change",sig["yoy"],"percent","history-derived signal",sig["source"],
            sig["prior_month"]+" to "+sig["month"],sig["cutoff"],sig["download"],
            "Same-vintage calculation; effective vintage "+sig["vintage"],
            "CPI reserve rule is a policy judgment, not demonstrated market-timing alpha.")
        add("Effective BIL floor",p["floor"]*100,"percent of portfolio","policy calculation",mandate_source,
            "Active scenario",monitor_cutoff,sig["download"],"Maximum of entered floor and CPI-triggered floor",
            "Not a forecast of drawdown protection.")
    else:
        add("CPI signal","unavailable","not applicable","missing", "data/cpi-vintages.json","Active scenario",monitor_cutoff,
            "See archived vintage ledger","No eligible signal; allocation search blocked","No later vintage is substituted.")
    for e in evidence["items"]:
        add(e["id"],e["context"],"qualitative evidence","published narrative",e["source"],e["locator"]+"; published "+e["published"],
            corporate_cutoff,"Source-page check "+evidence["checked_on"],"Exact quote archived for AI citation guard",
            "Citation matching does not establish that the AI's interpretation is correct.")
    return rows


def source_hashes():
    """Actual current file hashes; not authentication of a former exported run."""
    names=["amazon-inputs.json","prices.csv","cpi-vintages.json","evidence.json","portfolio-source-ledger.json","reuse-ledger.json"]
    return {"data/"+name:hashlib.sha256((ROOT/"data"/name).read_bytes()).hexdigest() for name in names}


def _cell(value):
    return str(value).replace("|","\\|").replace("\n"," ").replace("\r","")


def committee_packet(result, diagnostics=None):
    """Markdown export of the actual supplied result, retaining unresolved work."""
    c=result["company_metrics"]
    p=result["portfolio"]
    lines=[AI_DISCLOSURE,"",EDUCATION_DISCLOSURE,"", "# Committee decision packet", "",
           "**Investment action:** "+result["investment_action"],"",
           "**System decision:** "+result["system_decision"],"",
           "**Mode:** "+result["mode"],"",
           "## Dates and scope","",
           "| Record | Date or period |","| --- | --- |",
           "| Corporate information cutoff | "+str(result["corporate_information_cutoff"])+" |",
           "| Portfolio snapshot | "+str(result["monitor_snapshot"])+" |",
           "| Price estimate endpoint | "+str(result.get("portfolio_price_end") or "unavailable")+" |",
           "| Return-estimation window | "+str(result["portfolio_settings"]["window"])+" monthly returns |", "",
           "This is an archived-data rehearsal, not a contemporaneous strategy backtest. The two prior projects have different source dates. No current trade authorization follows from this export.","",
           "## Corporate result","", "Money is USD millions; coverage is times.","",
           "| Measure | Result |","| --- | ---: |"]
    for name,key in [("First forecast year","first_year"),("Cash capex","cash_capex"),("Operating cash flow","operating_cash_flow"),
                     ("Cash after capex","cash_after_capex"),("Cash coverage","cash_coverage"),("FCFF","fcff"),
                     ("Additional modeled borrowing","additional_borrowing"),("Final-year FCFF","final_year_fcff")]:
        lines.append("| "+name+" | "+(str(c[key]) if key=="first_year" else _display(c[key]))+" |")
    lines.extend(["","Cash after capex and economic FCFF are different definitions. Company-wide investment is not isolated AI spending. A cash shortfall is not proof of insolvency.","",
                  "## Mandate and allocations","", "| Active input | Value |","| --- | ---: |"])
    labels={"target":"Net objective (%)","vol_limit":"Annual volatility limit (%)","reserve":"BIL minimum before CPI (%)",
            "cost_bp":"Switching cost (bp per dollar switched)","window":"Monthly returns","qqq_shift":"QQQ shift (percentage points)","lag":"Signal delay (days)"}
    for key,value in result["portfolio_settings"].items():
        lines.append("| "+labels.get(key,key)+" | "+_display(value)+" |")
    floor=p.get("floor")
    lines.extend(["", "Effective BIL minimum: "+("unavailable" if floor is None else f"{floor*100:.3f}%")+".","",
                  "| Portfolio | Net estimate (%) | Annual volatility (%) | BIL (%) | Verdict / failed rule |", "| --- | ---: | ---: | ---: | --- |"])
    for name, item in p.get("results",{}).items():
        if item is None:
            lines.append("| "+_cell(name)+" | — | — | — | No eligible mix |")
        else:
            verdict=item["verdict"]+": "+("; ".join(item["rules"]) or "all numerical mandate tests")
            lines.append(f"| {_cell(name)} | {100*item['net']:.6f} | {100*item['risk']:.6f} | {100*item['reserve']:.3f} | {_cell(verdict)} |")
    if not p.get("results"):
        lines.append("| All portfolios | — | — | — | "+_cell(p.get("stop") or "Unavailable")+" |")
    chosen=p.get("results",{}).get("Constrained")
    if chosen:
        lines.extend(["", "**Computed constrained weights:** "+", ".join(f"{name} {value*100:.3f}%" for name,value in chosen["weights"].items())+".","",
                      f"Eligible mixes: {p.get('feasible','not recorded')}. One-way turnover: {chosen['turnover']*100:.6f}%. First-year cost: {chosen['cost']*100:.6f} percentage points."])
    if "uncertainty" in result:
        study = result["uncertainty"]
        lines.extend(["", "## Revised mandate and uncertainty", "",
            "Approved December 10: 3% real annual growth over five years, no withdrawals. At the retained 2.5% planning inflation estimate, the compounded nominal planning hurdle is 5.575%. A 10% peak-to-current drop pauses new allocations and discretionary rebalancing for review; it does not guarantee a maximum loss.", "",
            f"Ordinary qualifying mixes: {study['nominal']['feasible']}; uncertainty-qualified mixes: {study['feasible']}. Bounds use joint block resampling and approximate simultaneous mean coverage, not guaranteed future returns.", "",
            "| Nominal candidate | Net estimate (%) | Conservative net bound (%) | Verdict including uncertainty |",
            "| --- | ---: | ---: | --- |"])
        for name, item in study["comparisons"].items():
            lines.append(f"| {_cell(name)} | {100*item['net']:.3f} | {100*item['lower_net']:.3f} | {item['verdict']} |")
        lines.extend(["", "Observed drawdown: **"+result["drawdown"]["status"]+"**. Missing NAV is not a passing observation.", "",
            "Method and saved stresses: https://github.com/mcioccia/Amazon-Capstone/blob/main/docs/uncertainty-analysis.md"])
    lines.extend(["", "## Combined gate", "", "**"+result["gate"]["new_allocation_status"]+"**", ""])
    if result["gate"].get("scope"):
        scope=result["gate"]["scope"]
        lines.extend(["**Monitoring scope:** "+_cell(json.dumps(scope,sort_keys=True) if isinstance(scope,dict) else scope),""])
    reasons=result["gate"].get("reasons",[])
    lines.extend("- "+_cell(reason) for reason in reasons)
    if not reasons:
        lines.append("No numerical or accepted-AI gate reason in this scenario. This does not override the separate system-use blockers or establish committee authorization.")
    checks=result["company"].get("checks",[])
    failed=[x["name"] for x in checks if not x["passed"]]
    lines.extend(["", "Accounting/model checks: "+("FAIL — "+"; ".join(failed) if failed else f"PASS ({len(checks)} checks)")+".","",
                  "## AI review status","",
                  "The generative-AI component interprets evidence; financial arithmetic remains in code. Exact quotations and an input fingerprint do not guarantee sound interpretation.", ""])
    ai_errors=result.get("ai_guard_errors",[])
    lines.extend("- "+_cell(error) for error in ai_errors)
    if not ai_errors:
        lines.append("The supplied review passed the program's acceptance checks. This is not independent evidence of the reviewer's identity or of semantic correctness. Retain the original AI record and analyst challenge.")
    lines.extend(["", "## Remaining evidence and restrictions", ""])
    lines.extend("- "+_cell(x) for x in result.get("system_blockers",[]))
    lines.extend(["- Independent student source check, fresh pre-run prediction commit, actual challenge record, partner reproduction and final recordings require their actual artifacts; this export does not mark them complete.",
                  "- The code does not know underlying fund holdings unless a dated file is supplied. Holdings parsing checks arithmetic, not source truth or historical publication timing; the explorer is informational and does not feed the decision gate. It does not translate Amazon growth directly into an ETF return."])
    if result.get("evidence_register"):
        lines.extend(["", "## Recorded evidence and pending human work", "", "| Evidence | Status | File |", "| --- | --- | --- |"])
        lines.extend("| "+_cell(row["Evidence"])+" | "+_cell(row["Status"])+" | "+_cell(row["File"])+" |" for row in result["evidence_register"])
        lines.extend(["", "The dated register supersedes old administrative pending labels in archived engine outputs. It does not change numerical results, AI acceptance checks or the investment gate. Recorded evidence is not automatic committee approval."])
    if diagnostics is not None:
        lines.extend(["", "## Attached diagnostic results", "", "Supplied code-computed diagnostic outputs, not a new run or a probability forecast.", "", "```json",json.dumps(diagnostics,indent=2,allow_nan=False,default=str),"```"])
    lines.extend(["", "## Source fingerprints at export", "", "Hashes identify the source files currently on disk. Keep the full scenario JSON; the hashes do not authenticate an independently supplied older result.","",
                  "| File | SHA-256 |", "| --- | --- |"])
    lines.extend("| "+name+" | `"+sha+"` |" for name,sha in source_hashes().items())
    lines.extend(["", "## Source register", ""])
    unique=[]
    for row in build_lineage(result):
        source=row["source"]
        if source.startswith("https://") and source not in unique:
            unique.append(source)
            lines.append("- ["+_cell(row["input"])+"]("+source+")")
    return "\n".join(lines)+"\n"


def _iso_date(value, label):
    if not isinstance(value,str):
        raise ValueError(label+" must use YYYY-MM-DD.")
    try:
        parsed=date.fromisoformat(value)
    except ValueError:
        raise ValueError(label+" must use YYYY-MM-DD.") from None
    if parsed.isoformat()!=value:
        raise ValueError(label+" must use YYYY-MM-DD.")
    return parsed


def validate_holdings_csv(text, cutoff=monitor.MONITOR_DATE):
    """Validate issuer-level holdings; unknown positions remain unknown.

    Exact columns: fund,issuer,weight_pct,as_of,source. All rows share one date.
    Duplicate fund/issuer rows are rejected; aggregate an issuer before upload.
    """
    cutoff_date=_iso_date(cutoff,"Decision cutoff")
    if not isinstance(text,str) or not text.strip():
        raise ValueError("Provide nonempty CSV text.")
    reader=csv.DictReader(io.StringIO(text.lstrip("\ufeff")))
    if reader.fieldnames!=HOLDING_COLUMNS:
        raise ValueError("Holdings columns must be exactly: "+",".join(HOLDING_COLUMNS))
    rows=[]; pairs=set(); dates=set(); totals={}
    for line,row in enumerate(reader,start=2):
        if None in row or any(value is None for value in row.values()):
            raise ValueError(f"Row {line} has the wrong number of fields.")
        fund=row["fund"].strip().upper()
        issuer=row["issuer"].strip().upper()
        if fund not in allocation.FUNDS:
            raise ValueError(f"Row {line}: unsupported fund {fund!r}.")
        if not issuer or len(issuer)>120 or any(ord(c)<32 for c in issuer):
            raise ValueError(f"Row {line}: issuer label is missing or invalid.")
        try:
            weight=float(row["weight_pct"])
        except ValueError:
            raise ValueError(f"Row {line}: weight_pct must be numeric.") from None
        if not math.isfinite(weight) or not 0<=weight<=100:
            raise ValueError(f"Row {line}: weight_pct must be finite and within 0–100.")
        observed=_iso_date(row["as_of"].strip(),f"Row {line} as_of")
        if observed>cutoff_date:
            raise ValueError(f"Row {line}: holdings date is later than the decision cutoff.")
        dates.add(observed.isoformat())
        if len(dates)>1:
            raise ValueError("Holdings must use one date across all funds; mixed fund dates are not accepted.")
        source=row["source"].strip()
        url=urlparse(source)
        if url.scheme not in ("http","https") or not url.netloc or url.username or url.password:
            raise ValueError(f"Row {line}: source must be a public HTTP(S) URL without credentials.")
        if (fund,issuer) in pairs:
            raise ValueError(f"Row {line}: duplicate fund/issuer; aggregate securities of an issuer before upload.")
        pairs.add((fund,issuer))
        totals[fund]=totals.get(fund,0.0)+weight
        if totals[fund]>100+1e-8:
            raise ValueError(f"{fund} holdings weights exceed 100%.")
        rows.append(dict(fund=fund,issuer=issuer,weight_pct=weight,as_of=observed.isoformat(),source=source))
    if not rows:
        raise ValueError("Holdings CSV contains no holdings rows.")
    return {"rows":rows,"as_of":next(iter(dates)),"decision_cutoff":cutoff,
            "fund_coverage_pct":{fund:min(100.0,totals.get(fund,0.0)) for fund in allocation.FUNDS},
            "sources":sorted({r["source"] for r in rows}),
            "point_in_time_status":"Not established: as_of is the holdings measurement date, not its publication date. A date on or before the cutoff does not prove the file was knowable then.",
            "use":"Informational explorer only; not an input to the trade or review gate until provenance is validated.",
            "limitation":"Parsing does not independently verify source URLs or values. Coverage below 100% is partial; missing positions are not estimated."}


def issuer_lookthrough(holdings, portfolio_weights, issuer="AMZN"):
    """Conservative issuer bounds in portfolio percent; weights are fractions.

    Only a trimmed, uppercased exact label matches. 'Amazon' is not mapped to AMZN.
    Upper bounds assign all unreported holdings to this issuer: bounds, not estimates.
    """
    if not isinstance(holdings,dict) or not isinstance(holdings.get("rows"),list):
        raise ValueError("Pass a result from validate_holdings_csv.")
    buffer=io.StringIO(); writer=csv.DictWriter(buffer,fieldnames=HOLDING_COLUMNS)
    writer.writeheader()
    try:
        for row in holdings["rows"]:
            writer.writerow(row)
    except (ValueError,TypeError):
        raise ValueError("Malformed holdings rows.") from None
    parsed=validate_holdings_csv(buffer.getvalue(),holdings.get("decision_cutoff",monitor.MONITOR_DATE))
    if not isinstance(portfolio_weights,dict) or not portfolio_weights:
        raise ValueError("Portfolio weights must be a nonempty fund-to-fraction mapping.")
    if any(fund not in allocation.FUNDS for fund in portfolio_weights):
        raise ValueError("Portfolio contains an unsupported fund.")
    for weight in portfolio_weights.values():
        if isinstance(weight,bool) or not isinstance(weight,(int,float)) or not math.isfinite(weight) or not 0<=weight<=1:
            raise ValueError("Portfolio weights must be finite fractions within 0–1.")
    if abs(sum(portfolio_weights.values())-1)>1e-8:
        raise ValueError("Portfolio weights must sum to one.")
    if not isinstance(issuer,str) or not issuer.strip():
        raise ValueError("Use a nonempty exact issuer label.")
    target=issuer.strip().upper()
    detail=[]; known=0.0; upper=0.0; covered=0.0
    for fund,weight in portfolio_weights.items():
        fund_exposure=sum(r["weight_pct"] for r in parsed["rows"] if r["fund"]==fund and r["issuer"]==target)
        coverage=parsed["fund_coverage_pct"][fund]
        lower=weight*fund_exposure
        high=weight*min(100.0,fund_exposure+100.0-coverage)
        known+=lower; upper+=high; covered+=weight*coverage
        detail.append(dict(fund=fund,portfolio_weight_pct=weight*100,reported_holdings_coverage_pct=coverage,
                           known_issuer_within_fund_pct=fund_exposure,portfolio_lower_bound_pct=lower,
                           portfolio_upper_bound_pct=high))
    return {"issuer":target,"as_of":parsed["as_of"],"known_exposure_pct":known,"lower_bound_pct":known,
            "upper_bound_pct":min(100.0,upper),"portfolio_coverage_pct":covered,
            "status":"complete uploaded coverage" if abs(covered-100)<1e-8 else "partial coverage; bounds, not an exposure estimate",
            "by_fund":detail,"sources":parsed["sources"],
            "point_in_time_status":parsed["point_in_time_status"],"use":parsed["use"],
            "limitation":"Exact issuer label only; no guessed name mapping. Source URLs and supplied values are not independently verified. Bounds rely on the uploaded snapshot's truthfulness. Missing weight could contain additional exposure; correlations do not measure holdings overlap."}


if __name__=="__main__":
    print(AI_DISCLOSURE)
    print(EDUCATION_DISCLOSURE)
    print("Use build_lineage, committee_packet or the validated holdings helpers from the app.")
