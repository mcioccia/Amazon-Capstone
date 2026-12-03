"""OpenAI Codex assisted. Educational purposes only; not investment advice.

CSV holdings below are explicitly fabricated software test fixtures, not fund data.
"""
import copy
import csv
import io
import json
import unittest
from pathlib import Path
import governance


def sample_csv(rows):
    stream=io.StringIO()
    writer=csv.writer(stream)
    writer.writerow(governance.HOLDING_COLUMNS)
    writer.writerows(rows)
    return stream.getvalue()


def row(fund="QQQ",issuer="AMZN",weight=10,day="2026-09-30",source="https://example.org/test-fixture"):
    return [fund,issuer,weight,day,source]


class GovernanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base=json.loads((governance.ROOT/"outputs/base-result.json").read_text(encoding="utf-8"))

    def test_lineage_has_real_sources_and_missing_download_honesty(self):
        result=copy.deepcopy(self.base)
        result["company_inputs"]["aws_growth"]=0.23
        rows=governance.build_lineage(result)
        required={"input","value","unit","label","source","period","cutoff","download","check","limitation"}
        self.assertTrue(all(set(r)==required for r in rows))
        growth=next(r for r in rows if r["input"]=="AWS growth in 2026")
        self.assertEqual(growth["value"],"23")
        self.assertEqual(growth["label"],"judgment")
        history=next(r for r in rows if r["input"]=="Reported operating cash flow")
        self.assertEqual(history["value"],"139,514")
        self.assertIn("not recorded",history["download"])
        qqq=next(r for r in rows if r["input"]=="QQQ adjusted prices")
        self.assertIn("2026-10-22",qqq["download"])
        self.assertEqual(qqq["source"],"https://finance.yahoo.com/quote/QQQ/history/")

    def test_packet_uses_active_result_and_two_disclosures(self):
        result=copy.deepcopy(self.base)
        result["portfolio_settings"]["cost_bp"]=18
        result["company_metrics"]["cash_capex"]=210123
        packet=governance.committee_packet(result,{"test_fixture":True})
        self.assertTrue(packet.startswith(governance.AI_DISCLOSURE+"\n\n"+governance.EDUCATION_DISCLOSURE))
        self.assertIn("210,123",packet)
        self.assertIn("Switching cost (bp per dollar switched) | 18",packet)
        self.assertIn("REVIEW REQUIRED",packet)
        self.assertIn("A real AI evidence review is pending.",packet)
        self.assertIn("does not mark them complete",packet)
        self.assertIn("data/prices.csv",packet)
        self.assertIn('"test_fixture": true',packet)

    def test_packet_handles_missing_signal_without_fabricating_mix(self):
        result=copy.deepcopy(self.base)
        result["portfolio"]={"signal":None,"results":{},"floor":None,"stop":"No eligible CPI vintage."}
        result["portfolio_price_end"]=None
        packet=governance.committee_packet(result)
        self.assertIn("No eligible CPI vintage",packet)
        self.assertIn("Effective BIL minimum: unavailable",packet)
        self.assertNotIn("Computed constrained weights",packet)
        self.assertTrue(any(r["label"]=="missing" for r in governance.build_lineage(result)))

    def test_complete_holdings_exact_exposure(self):
        text=sample_csv([row(weight=20),row(issuer="OTHER",weight=80),row("ONEQ","OTHER",100)])
        holdings=governance.validate_holdings_csv(text)
        result=governance.issuer_lookthrough(holdings,{"QQQ":.5,"ONEQ":.5})
        self.assertAlmostEqual(result["known_exposure_pct"],10)
        self.assertAlmostEqual(result["lower_bound_pct"],10)
        self.assertAlmostEqual(result["upper_bound_pct"],10)
        self.assertAlmostEqual(result["portfolio_coverage_pct"],100)
        self.assertIn("not its publication date",result["point_in_time_status"])
        self.assertIn("not an input",result["use"])

    def test_partial_holdings_bounds_and_missing_fund(self):
        holdings=governance.validate_holdings_csv(sample_csv([row(),row(issuer="MSFT",weight=20),row("ONEQ","OTHER",80)]))
        result=governance.issuer_lookthrough(holdings,{"QQQ":.6,"ONEQ":.4})
        self.assertAlmostEqual(result["known_exposure_pct"],6)
        self.assertAlmostEqual(result["upper_bound_pct"],56)
        self.assertAlmostEqual(result["portfolio_coverage_pct"],50)
        result=governance.issuer_lookthrough(holdings,{"QQQ":.5,"BIL":.5})
        self.assertAlmostEqual(result["lower_bound_pct"],5)
        self.assertAlmostEqual(result["upper_bound_pct"],90)
        self.assertAlmostEqual(result["portfolio_coverage_pct"],15)
        self.assertIn("partial coverage",result["status"])

    def test_exact_issuer_labels_not_guessed_company_names(self):
        holdings=governance.validate_holdings_csv(sample_csv([row(issuer="Amazon",weight=20),row(issuer="OTHER",weight=80)]))
        result=governance.issuer_lookthrough(holdings,{"QQQ":1.0})
        self.assertEqual(result["known_exposure_pct"],0)
        self.assertEqual(result["upper_bound_pct"],0)
        holdings=governance.validate_holdings_csv(sample_csv([row(issuer=" amzn ",weight=20),row(issuer="OTHER",weight=80)]))
        self.assertEqual(governance.issuer_lookthrough(holdings,{"QQQ":1.0})["known_exposure_pct"],20)

    def test_reject_duplicate_mixed_future_and_malformed_dates(self):
        for rows in [[row(),row(issuer="amzn")], [row(),row("ONEQ",day="2026-08-31")],
                     [row(day="2026-10-31")],[row(day="20260930")],[row(day="2026-02-30")]]:
            with self.subTest(rows=rows),self.assertRaises(ValueError):
                governance.validate_holdings_csv(sample_csv(rows))

    def test_reject_bad_weights_totals_fund_and_sources(self):
        for rows in [[row(weight=w)] for w in ["NaN","inf",-1,101,"oops"]]+[
            [row(weight=60),row(issuer="OTHER",weight=41)], [row(fund="UNKNOWN")],
            [row(issuer="")], [row(source="")], [row(source="javascript:alert(1)")],
            [row(source="https://user:secret@example.org/")]]:
            with self.subTest(rows=rows),self.assertRaises(ValueError):
                governance.validate_holdings_csv(sample_csv(rows))

    def test_reject_malformed_csv_and_nonfraction_portfolio_weights(self):
        for text in ["", "fund,issuer,weight,as_of,source\n", sample_csv([]),sample_csv([row()])+"bad,row\n"]:
            with self.subTest(text=text),self.assertRaises(ValueError):
                governance.validate_holdings_csv(text)
        holdings=governance.validate_holdings_csv(sample_csv([row(weight=100)]))
        for weights in [{"QQQ":50,"BIL":50},{"QQQ":float("nan")},{"QQQ":.9},{"QQQ":True},{"UNKNOWN":1}]:
            with self.subTest(weights=weights),self.assertRaises(ValueError):
                governance.issuer_lookthrough(holdings,weights)

    def test_forged_coverage_recomputed_and_input_preserved(self):
        holdings=governance.validate_holdings_csv(sample_csv([row(weight=10)]))
        holdings["fund_coverage_pct"]["QQQ"]=100
        before=copy.deepcopy(holdings)
        result=governance.issuer_lookthrough(holdings,{"QQQ":1.0})
        self.assertEqual(result["portfolio_coverage_pct"],10)
        self.assertEqual(result["upper_bound_pct"],100)
        self.assertEqual(holdings,before)


if __name__=="__main__":
    print(governance.AI_DISCLOSURE)
    print(governance.EDUCATION_DISCLOSURE)
    unittest.main()
