"""OpenAI Codex assisted. Educational purposes only; not investment advice.

Test fixtures are fabricated software inputs, NOT AI-generated research evidence.
These probes are disclosed development tests, not the student's locked experiment.
"""
import copy
import io
import json
import unittest
from contextlib import redirect_stdout
import ai_review
import allocation
import corporate
import monitor
import portfolio


class IntegratedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = monitor.run()

    def test_published_training_case(self):
        with redirect_stdout(io.StringIO()):
            portfolio.self_test()

    def test_saved_portfolio_reproduces(self):
        p = self.base["portfolio"]
        mix = p["results"]["Constrained"]
        self.assertAlmostEqual(mix["net"]*100,7.4980341702262,places=9)
        self.assertAlmostEqual(mix["risk"]*100,7.240552784237987,places=9)
        self.assertEqual(p["feasible"],655)
        self.assertEqual(mix["weights"],dict(QQQ=.15,ONEQ=.05,VUG=.15,BIL=.65,IEF=0,LQD=0))
        self.assertEqual(p["results"]["Equal weight"]["verdict"],"FAIL")
        self.assertEqual(p["results"]["Inverse volatility"]["verdict"],"FAIL")

    def test_historical_cash_definition(self):
        h = corporate.load()["history"]
        self.assertEqual(h["cash_capex"]-h["capex_proceeds"],128320)
        self.assertEqual(h["cfo"]-(h["cash_capex"]-h["capex_proceeds"]),11194)

    def test_linked_accounts_balance_and_injected_error_blocks(self):
        self.assertTrue(all(c["passed"] for c in self.base["company"]["checks"]))
        broken = corporate.calculate(monitor.BASE,break_cash=True)
        self.assertFalse(broken["valid"])
        gate = monitor.release_gate(monitor.summarize_company(broken),self.base["portfolio"],"no_additional_concern")
        self.assertFalse(gate["eligible_for_committee_review_only"])
        self.assertIn("Amazon accounting or funding checks fail.",gate["reasons"])

    def test_cross_component_contradiction(self):
        self.assertEqual(self.base["portfolio"]["results"]["Constrained"]["verdict"],"PASS")
        gate = monitor.release_gate(self.base["company_metrics"],self.base["portfolio"],"no_additional_concern")
        self.assertLess(self.base["company_metrics"]["cash_coverage"],1)
        self.assertFalse(gate["eligible_for_committee_review_only"])
        self.assertTrue(any("does not cover" in x for x in gate["reasons"]))

    def test_shared_input_changes_real_gate(self):
        lower = monitor.summarize_company(corporate.calculate(monitor.BASE | {"capex_2026":160000}))
        self.assertGreater(lower["cash_coverage"],1)
        gate = monitor.release_gate(lower,self.base["portfolio"],"no_additional_concern")
        self.assertTrue(gate["eligible_for_committee_review_only"])
        self.assertFalse(monitor.release_gate(lower,self.base["portfolio"],"review_required")["eligible_for_committee_review_only"])
        # The fixed AI labels above are test fixtures, never recorded as actual AI output.

    def test_bad_shared_unit_and_nan_block(self):
        metrics = self.base["company_metrics"] | {"unit":"USD billions","cash_coverage":float("nan")}
        gate = monitor.release_gate(metrics,self.base["portfolio"],"no_additional_concern")
        self.assertTrue(any("unit" in x for x in gate["reasons"]))
        self.assertTrue(any("Non-finite" in x for x in gate["reasons"]))

    def fixture(self):
        packet=self.base["ai_packet"]
        return {
            "packet_sha256":ai_review.digest(packet),"assessment":"review_required",
            "claims":[{"judgment":"The investment scope makes isolated attribution uncertain.","evidence_id":e["id"],"quote":e["quote"]} for e in packet["evidence"][:2]],
            "counterargument":"Management may see demand evidence unavailable in this abbreviated packet.",
            "limitation":"These materials cannot establish an equity fund return or authorize a trade.",
        }

    def test_ai_guard_valid_fixture_not_live_evidence(self):
        parsed,errors=ai_review.validate_response(json.dumps(self.fixture()),self.base["ai_packet"])
        self.assertEqual(errors,[])
        record=ai_review.record_review(self.base["ai_packet"],json.dumps(parsed),"TEST FIXTURE","Manual protocol","test only")
        self.assertTrue(ai_review.accepted_review(record,self.base["ai_packet"])[1])

    def test_ai_guards_unsupported_number_quote_and_stale_input(self):
        for mutation in ["number","quote","digest","unknown_source","extra_field"]:
            r=self.fixture()
            if mutation=="number": r["claims"][0]["judgment"]="The return will be 40 percent next year."
            if mutation=="quote": r["claims"][0]["quote"]="guaranteed capital returns"
            if mutation=="digest": r["packet_sha256"]="old"
            if mutation=="unknown_source": r["claims"][0]["evidence_id"]="invented"
            if mutation=="extra_field": r["buy_now"]=True
            self.assertTrue(ai_review.validate_response(json.dumps(r),self.base["ai_packet"])[1],mutation)
        self.assertTrue(ai_review.validate_response("not json",self.base["ai_packet"])[1])

    def test_prompt_requires_real_review_without_answer_placeholders(self):
        prompt=ai_review.build_prompt(self.base["ai_packet"])
        self.assertIn(ai_review.PROMPT_VERSION,prompt)
        self.assertIn("TWO TO FOUR",prompt)
        self.assertIn("TWO DIFFERENT",prompt)
        self.assertIn(ai_review.digest(self.base["ai_packet"]),prompt)
        self.assertNotIn("review_required OR no_additional_concern",prompt)
        self.assertNotIn("A substantive opposing interpretation without digits",prompt)

    def test_ai_guard_rejects_copied_template_even_with_valid_citations(self):
        r=self.fixture()
        r["counterargument"]="A substantive opposing interpretation without digits"
        r["limitation"]="What this evidence cannot establish, without digits"
        _,errors=ai_review.validate_response(json.dumps(r),self.base["ai_packet"])
        self.assertTrue(any("Template text" in x for x in errors))

    def test_ai_guard_rejects_multiple_assessments_and_single_claim(self):
        r=self.fixture()
        r["assessment"]="review_required OR no_additional_concern OR insufficient_evidence"
        r["claims"]=r["claims"][:1]
        _,errors=ai_review.validate_response(json.dumps(r),self.base["ai_packet"])
        self.assertIn("Unsupported assessment.",errors)
        self.assertIn("Provide two to four grounded claims.",errors)
        self.assertIn("At least two different supported citations are required.",errors)

    def test_previous_prompt_does_not_silently_become_current_review(self):
        record=ai_review.record_review(self.base["ai_packet"],json.dumps(self.fixture()),"TEST FIXTURE","Manual protocol","test only")
        record["prompt"]="An earlier test prompt"
        record["human_review_note"]="TEST FIXTURE: semantic review is not real evidence."
        original=copy.deepcopy(record)
        _,errors=ai_review.accepted_review(record,self.base["ai_packet"])
        self.assertIn("Archived prompt does not match current inputs.",errors)
        self.assertEqual(record,original)

    def test_input_mutation_does_not_leak(self):
        inputs=copy.deepcopy(monitor.BASE)
        old=copy.deepcopy(inputs)
        corporate.calculate(inputs)
        self.assertEqual(inputs,old)
        self.assertEqual(monitor.BASE,old)

    def test_no_current_authorization(self):
        self.assertIn("HISTORICAL",self.base["mode"])
        self.assertEqual(self.base["system_decision"],"REVISE before decision use")
        self.assertTrue(self.base["ai_guard_errors"])

    def test_recommendation_changes_when_mandate_infeasible(self):
        r=monitor.run(portfolio_settings=allocation.BASE | {"reserve":90.0})
        self.assertIsNone(r["portfolio"]["results"]["Constrained"])
        self.assertTrue(r["investment_action"].startswith("Defer allocation:"))
        self.assertTrue(any(x["check"]=="Portfolio mandate" and x["status"]=="REVIEW" for x in r["gate"]["rules"]))

    def test_review_binds_source_hashes_and_dates(self):
        packet=self.base["ai_packet"]
        self.assertIn("source_sha256",packet["lineage"])
        self.assertEqual(packet["lineage"]["corporate_information_cutoff"],"2026-02-06")
        changed=copy.deepcopy(packet)
        changed["lineage"]["portfolio_exercise_cutoff"]="2026-11-30"
        self.assertTrue(ai_review.validate_response(json.dumps(self.fixture()),changed)[1])

    def test_amazon_escalation_does_not_apply_to_no_monitored_equity(self):
        fixture={"results":{"Constrained":{"verdict":"PASS","weights":{"BIL":1.0}}}}
        gate=monitor.release_gate(self.base["company_metrics"],fixture,None)
        self.assertEqual(gate["monitored_equity_share"],0)
        self.assertTrue(gate["eligible_for_committee_review_only"])
        self.assertTrue(any("informational only" in x["observed"] for x in gate["rules"]))
        self.assertTrue(all(x["status"]=="NOT APPLICABLE" for x in gate["rules"] if x["check"] in ("Operating cash-flow coverage","Additional borrowing","AI evidence challenge")))

    def test_reject_undefined_or_nonfinite_controls(self):
        with self.assertRaises(ValueError): monitor.run({"capex_2026":200000})
        with self.assertRaises(ValueError): monitor.run(portfolio_settings=allocation.BASE | {"cost_bp":float("nan")})
        with self.assertRaises(ValueError): corporate.calculate({"aws_growth":float("inf")})
        with self.assertRaises(ValueError): monitor.run(portfolio_settings=allocation.BASE | {"window":36.5})


if __name__ == "__main__":
    print(monitor.NOTICE)
    unittest.main()
