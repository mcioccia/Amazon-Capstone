"""OpenAI Codex assisted. Educational purposes only; not investment advice."""
import io
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path
import monitor

ROOT=Path(__file__).resolve().parent

def main():
    print(monitor.NOTICE)
    stream=io.StringIO()
    tests=unittest.defaultTestLoader.discover(str(ROOT/"tests"))
    result=unittest.TextTestRunner(stream=stream,verbosity=2).run(tests)
    report=stream.getvalue()
    print(report)
    (ROOT/"outputs/test-output.txt").write_text(monitor.NOTICE+"\n"+report,encoding="utf-8")
    (ROOT/"outputs/validation.json").write_text(json.dumps({"disclosure":monitor.NOTICE,"run_utc":datetime.now(timezone.utc).isoformat(),"tests_run":result.testsRun,"failures":len(result.failures),"errors":len(result.errors),"passed":result.wasSuccessful(),"scope":"Automated development tests; not a human source check, partner cold run or locked prediction."},indent=2),encoding="utf-8")
    if not result.wasSuccessful():
        raise SystemExit(1)

if __name__=="__main__":
    main()
