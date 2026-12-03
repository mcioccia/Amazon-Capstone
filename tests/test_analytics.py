"""OpenAI Codex assisted. Educational purposes only; not investment advice."""
import copy
import unittest
import allocation
import analytics
import corporate
import monitor


class AnalyticsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base=monitor.run()

    def test_cash_bridge_every_year(self):
        for row in self.base["company"]["years"]:
            b=analytics.cash_bridge(self.base["company"],row["year"])
            self.assertTrue(b["valid"])
            self.assertAlmostEqual(b["fcff_residual"],0,places=7)
            self.assertAlmostEqual(b["cash_residual"],0,places=7)
        first=analytics.cash_bridge(self.base["company"])
        self.assertAlmostEqual(first["closing_cash"],47228.15726988143,places=6)
        self.assertAlmostEqual(first["fcff"],-56848.111043366895,places=6)

    def test_coverage_solver_actual_engine_residual(self):
        inputs=copy.deepcopy(analytics.CORPORATE_BASE)
        result=analytics.capex_break_even(inputs)
        self.assertEqual(result["status"],"solved")
        self.assertLessEqual(abs(result["residual_cash"]),.01)
        self.assertAlmostEqual(result["root_capex"],164507.0303,places=1)
        self.assertEqual(inputs,analytics.CORPORATE_BASE)
        for delta,sign in [(-10,1),(10,-1)]:
            c=corporate.calculate(inputs | {"capex_2026":result["root_capex"]+delta})["years"][0]
            self.assertGreater(sign*(c["cfo"]-c["capex"]),0)

    def test_risk_contributions_reconcile(self):
        d=analytics.portfolio_diagnostics(self.base["portfolio"],allocation.BASE)
        self.assertEqual(d["status"],"valid")
        self.assertAlmostEqual(sum(r["share_of_variance_pct"] for r in d["risk_contributions"]),100,places=8)
        self.assertAlmostEqual(d["attribution_residual_pp"],0,places=8)
        bil=next(r for r in d["risk_contributions"] if r["fund"]=="BIL")
        self.assertAlmostEqual(bil["weight_pct"],65)
        self.assertAlmostEqual(bil["share_of_variance_pct"],1.449026792062772,places=7)

    def test_fixed_weight_cost_boundary(self):
        d=analytics.portfolio_diagnostics(self.base["portfolio"],allocation.BASE)
        boundary=d["fixed_weight_cost_ceiling_bp"]
        self.assertAlmostEqual(boundary,11.662242115765485,places=8)
        weights=self.base["portfolio"]["results"]["Constrained"]["weights"]
        low=analytics.measure_fixed_weights(weights,allocation.BASE | {"cost_bp":boundary-.01})
        high=analytics.measure_fixed_weights(weights,allocation.BASE | {"cost_bp":boundary+.01})
        self.assertEqual(low["verdict"],"PASS")
        self.assertEqual(high["verdict"],"FAIL")

    def test_comparison_to_self_zero(self):
        d=analytics.compare_to_base(self.base,self.base)
        self.assertTrue(all(row["change"]==0 for row in d["corporate"].values()))
        self.assertEqual(d["largest_weight_change_pp"],0)

    def test_unknown_signal_not_treated_as_zero_return(self):
        weights=self.base["portfolio"]["results"]["Constrained"]["weights"]
        result=analytics.measure_fixed_weights(weights,allocation.BASE | {"lag":90})
        self.assertFalse(result["valid"])
        self.assertIsNone(result["net"])
        self.assertEqual(result["verdict"],"NOT EVALUABLE")

    def test_no_mix_diagnostics_still_show_estimates(self):
        d=analytics.portfolio_diagnostics({"results":{"Constrained":None}},allocation.BASE)
        self.assertEqual(d["status"],"no_mix")
        self.assertIsNone(d["headroom"])
        self.assertEqual(len(d["estimates"]),6)

    def test_complete_statement_totals_and_waterfall(self):
        bridge=analytics.cash_bridge(self.base["company"])
        tables=bridge["statement_tables"]
        balance={r["line"]:r for r in tables["balance_sheet"]}
        cash={r["line"]:r for r in tables["cash_flow"]}
        for y in (str(r["year"]) for r in self.base["company"]["years"]):
            self.assertAlmostEqual(balance["TOTAL ASSETS"][y],balance["TOTAL LIABILITIES AND EQUITY"][y],places=6)
            self.assertAlmostEqual(cash["Opening cash"][y]+cash["NET CHANGE IN CASH"][y],cash["CLOSING CASH"][y],places=6)
        for steps in (bridge["fcff_steps"],bridge["cash_steps"]):
            self.assertEqual(steps[0]["kind"],"total")
            self.assertEqual(steps[-1]["kind"],"total")
            self.assertEqual(steps[-1]["start"],0)
            self.assertEqual(steps[-1]["end"],steps[-2]["running_total"])

    def test_public_scenarios_distinguish_adaptation_from_resilience(self):
        scenarios=analytics.scenario_library()
        self.assertEqual(scenarios["base_settings"],allocation.BASE)
        self.assertEqual(len(scenarios["corporate"]),9)
        row=next(r for r in scenarios["portfolio"] if r["changed_inputs"]=={"qqq_shift":-1.0})
        self.assertEqual(row["fixed_holdings"]["verdict"],"FAIL")
        self.assertEqual(row["reoptimized"]["verdict"],"PASS")
        self.assertGreater(row["largest_weight_change_pp"],0)
        infeasible=next(r for r in scenarios["portfolio"] if r["changed_inputs"]=={"reserve":90.0})
        self.assertIsNone(infeasible["reoptimized"])
        self.assertIsNone(infeasible["largest_weight_change_pp"])


if __name__=="__main__":
    print(analytics.NOTICE)
    unittest.main()
