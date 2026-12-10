"""OpenAI Codex assisted. Educational purposes only; not investment advice.

Automated Streamlit interactions, not a student/partner cold run.
"""
import json
from datetime import datetime, timezone
from pathlib import Path
from streamlit.testing.v1 import AppTest
import reporting

ROOT=Path(__file__).resolve().parent


def main():
    print(reporting.NOTICE)
    observations=[]
    at=AppTest.from_file(str(ROOT/"app.py"),default_timeout=90).run()

    def clean(label):
        if at.exception:
            raise AssertionError([(e.message,e.stack_trace) for e in at.exception])
        observations.append({"check":label,"passed":True})

    def metric(label):
        return next(m.value for m in at.metric if m.label==label)

    assert not at.get("doc_string"), "Accidental Streamlit object documentation in product UI"
    clean("All eight views render on initial load without an app exception or object dump")
    assert metric("Cash spending coverage")=="0.826×"
    assert metric("Portfolio net estimate")=="No mix"
    assert at.number_input(key="target").value==5.575
    assert metric("Observed drawdown status")=="NOT OBSERVED"
    assert any("does not pass acceptance" in x.value for x in at.warning)
    clean("Revised mandate loads, uncertainty rejects nominal-only pass and stale review stays invalid")
    at.number_input(key="observed_peak").set_value(100.0)
    at.number_input(key="observed_nav").set_value(90.0).run()
    assert metric("Observed drawdown status")=="PAUSE AND REVIEW"
    assert any("Pause and review" in x.value for x in at.markdown)
    clean("Synthetic NAV boundary probe pauses at exactly 10%; not a real paper observation")
    at.button(key="load_revised").click().run()
    assert metric("Observed drawdown status")=="NOT OBSERVED"
    clean("Revised reset clears synthetic NAV and restores policy hurdle")
    at.button(key="load_locked_test").click().run()
    assert metric("Cash spending coverage")=="0.787×"
    assert metric("New borrowing · 2027")=="$1.218bn"
    assert any("does not pass acceptance" in x.value for x in at.warning)
    clean("Test button restores all held-fixed inputs, reproduces coverage and rejects stale AI review")
    at.selectbox(key="pro_cash_year").set_value(2027).run()
    at.radio(key="pro_statement").set_value("Balance sheet").run()
    clean("2027 cash bridge and balance sheet drill-down render")
    at.number_input(key="target").set_value(40.0).run()
    assert metric("Portfolio net estimate")=="No mix"
    assert metric("2026 coverage · saved test")=="0.787×"
    assert any("Defer allocation" in x.value for x in at.markdown)
    clean("Infeasible live mandate stays infeasible; saved experiment remains unchanged")
    at.button(key="reset").click().run()
    assert metric("Cash spending coverage")=="0.826×"
    assert metric("Portfolio net estimate")=="7.498%"
    assert at.number_input(key="target").value==7.49
    assert at.selectbox(key="pro_cash_year").value==2027
    assert any("Completed Purdue review loaded" in x.value for x in at.success)
    clean("Base restore returns independent controls, numbers and archived AI acceptance")
    at.button(key="load_revised").click().run()
    assert metric("Portfolio net estimate")=="No mix"
    assert at.number_input(key="target").value==5.575
    clean("Return to revised mandate after verifying the archived base")
    path=ROOT/"outputs/mandate-2026-12-10/ui-checks.json"
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps({"disclosure":reporting.NOTICE,"run_utc":datetime.now(timezone.utc).isoformat(),
                              "scope":"Automated Streamlit interactions; not a partner cold run or human visual inspection.",
                              "passed":True,"checks":observations},indent=2)+"\n",encoding="utf-8")
    print("PASS:",len(observations),"dashboard workflow checks; revised mandate restored. Saved",path.relative_to(ROOT))


if __name__=="__main__":
    main()
