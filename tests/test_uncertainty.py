"""AI-assisted coursework checks; educational, not investment advice."""
import copy
import unittest
from unittest.mock import patch
import numpy as np
import allocation
import monitor
import reporting
import uncertainty as u


class UncertaintyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.study=u.assess()

    def test_goal_is_compounded_and_independent_of_prices(self):
        self.assertAlmostEqual(u.nominal_target_pct(),5.575,10)
        self.assertAlmostEqual(u.nominal_target_pct(4,3),7.12,10)
        self.assertEqual(allocation.BASE["target"],7.49)

    def test_drawdown_boundary_missing_and_invalid(self):
        self.assertEqual(u.drawdown_status()["status"],"NOT OBSERVED")
        self.assertEqual(u.drawdown_status(100,90)["status"],"PAUSE AND REVIEW")
        self.assertEqual(u.drawdown_status(100,90.01)["status"],"BELOW PAUSE TRIGGER")
        self.assertEqual(u.drawdown_status(100,0)["status"],"PAUSE AND REVIEW")
        for pair in ((0,0),(100,101),(100,-1),(True,0),(100,float("nan"))):
            with self.assertRaises(ValueError): u.drawdown_status(*pair)

    def test_joint_blocks_preserve_pairs_and_are_repeatable(self):
        r=np.column_stack([np.linspace(-.1,.1,24)]*2)
        a=u.simultaneous_lower_bounds(r,3,.9,500,123)
        b=u.simultaneous_lower_bounds(r,3,.9,500,123)
        np.testing.assert_array_equal(a["lower"],b["lower"])
        self.assertAlmostEqual(a["lower"][0],a["lower"][1],14)
        idx=u.block_indices(24,24,5,3,123)
        self.assertTrue(np.all((idx[:,1::3]-idx[:,0::3])%24==1))
        self.assertTrue(np.all((idx[:,2::3]-idx[:,1::3])%24==1))

    def test_confidence_monotonicity_and_constant_series(self):
        r=np.column_stack((np.arange(24)/1000,np.full(24,.002)))
        a=u.simultaneous_lower_bounds(r,3,.9,500,123)
        b=u.simultaneous_lower_bounds(r,3,.95,500,123)
        self.assertTrue(np.all(b["lower"]<=a["lower"]+1e-12))
        self.assertAlmostEqual(a["lower"][1],.024,12)

    def test_bounds_and_costs_reconcile(self):
        s=self.study;settings=s["settings"]
        _,_,data,bound=u.context(settings["window"])
        x=s["comparisons"]["Constrained"]
        w=np.array([x["weights"][f] for f in allocation.FUNDS])
        self.assertAlmostEqual(x["lower_net"],sum(w*bound["lower"])-x["cost"],13)
        dear=u.measure(x["weights"],settings|{"cost_bp":25.0},data,bound,s["nominal"]["floor"])
        self.assertAlmostEqual(x["lower_net"]-dear["lower_net"],x["turnover"]*.0015,13)
        self.assertGreaterEqual(x["haircut_pp"],0)

    def test_no_candidate_when_even_max_asset_bound_below_target(self):
        # Independent infeasibility certificate: a convex combination cannot
        # exceed its largest asset bound, even before nonnegative costs.
        s=self.study
        self.assertLess(max(x["lower_mean_pct"] for x in s["asset_bounds"]),s["settings"]["target"])
        self.assertIsNone(s["selected"])
        self.assertGreater(s["nominal"]["feasible"],0)

    def test_shorter_window_candidates_really_satisfy_rules(self):
        s=u.assess(u.revised_settings()|{"window":36})
        x=s["selected"]
        self.assertIsNotNone(x)
        self.assertGreaterEqual(x["lower_net"],s["settings"]["target"]/100-1e-12)
        self.assertLessEqual(x["risk"],.1+1e-12)
        self.assertEqual(x["verdict"],"PASS")

    def test_policy_overlay_cannot_release_nominal_pass(self):
        raw=monitor.run(portfolio_settings=u.revised_settings(),review=reporting.load_completed_review())
        before=copy.deepcopy(raw)
        current=u.apply_policy(raw)
        self.assertEqual(raw,before)
        self.assertEqual(raw["portfolio"]["results"]["Constrained"]["verdict"],"PASS")
        self.assertIsNone(current["portfolio"]["results"]["Constrained"])
        self.assertFalse(current["gate"]["eligible_for_committee_review_only"])
        self.assertTrue(current["ai_guard_errors"])

    def test_drawdown_and_invalid_accounts_take_precedence(self):
        raw=monitor.run(portfolio_settings=u.revised_settings())
        current=u.apply_policy(raw,100,90)
        self.assertEqual(current["gate"]["new_allocation_status"],"PAUSE AND REVIEW")
        raw["company_metrics"]["valid"]=False
        current=u.apply_policy(raw,100,90)
        self.assertIn("INVALID CORPORATE",current["gate"]["new_allocation_status"])
        self.assertIn("repair",current["investment_action"])

    def test_five_year_compounding_and_initial_cost(self):
        w={f:float(f=="BIL") for f in allocation.FUNDS}
        with patch("uncertainty.read_returns",return_value=(np.zeros((59,6)),[])):
            paths=u.five_year_paths(w,u.revised_settings(),replicates=100)
        initial=(5/6)*.001
        expected=100*((1-initial)**(1/5)/1.025-1)
        self.assertAlmostEqual(paths["real_cagr_median_pct"],expected,10)
        self.assertEqual(paths["resampled_share_hitting_pause_pct"],0)

    def test_original_experiment_is_unchanged(self):
        saved=reporting.load_experiment()
        self.assertEqual(saved["before"]["portfolio_settings"]["target"],7.49)
        self.assertEqual(saved["before"]["portfolio"],saved["after"]["portfolio"])


if __name__ == "__main__":
    print(u.NOTICE)
    unittest.main()
