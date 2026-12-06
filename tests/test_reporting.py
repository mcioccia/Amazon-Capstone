"""OpenAI Codex assisted. Educational purposes only; not investment advice."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
import monitor
import reporting


class ReportingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = reporting.load_experiment()

    def test_archive_chronology_checks_and_restoration_are_preserved(self):
        c = self.archive["comparison"]
        self.assertTrue(all(c["invariants"].values()))
        self.assertEqual(self.archive["before"], self.archive["restored-base"])
        self.assertAlmostEqual(c["company"]["cash_coverage"]["after"], .7871578917613401)
        self.assertEqual(c["prediction"]["central_coverage"], .77)
        self.assertEqual(c["prediction"]["borrowing_years"], [2027])

    def test_tampered_archive_is_not_presented_as_verified(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)/reporting.EXPERIMENT
            folder.mkdir(parents=True)
            for name in reporting.ARCHIVE_HASHES:
                (folder/name).write_bytes((reporting.ROOT/reporting.EXPERIMENT/name).read_bytes())
            bad = json.loads((folder/"after.json").read_text())
            bad["company_metrics"]["cash_coverage"] = 1.2
            (folder/"after.json").write_text(json.dumps(bad))
            with self.assertRaisesRegex(ValueError, "integrity failed"):
                reporting.load_experiment(directory)

    def test_presentation_only_updates_administrative_status(self):
        original = copy.deepcopy(self.archive["before"])
        shown = reporting.current_presentation(original)
        for key in original:
            if key != "system_blockers":
                self.assertEqual(shown[key], original[key], key)
        self.assertEqual(original, self.archive["before"])
        self.assertFalse(shown["ai_guard_errors"])
        self.assertTrue(any("cold run" in x for x in shown["system_blockers"]))
        self.assertFalse(any("not yet student-approved" in x for x in shown["system_blockers"]))
        self.assertEqual(shown["gate"]["new_allocation_status"], "REVIEW REQUIRED")

    def test_live_model_matches_frozen_base_and_test_with_original_ai_guard(self):
        review = reporting.load_completed_review()
        for key in ("before", "after"):
            frozen = self.archive[key]
            live = reporting.current_presentation(monitor.run(frozen["company_inputs"], frozen["portfolio_settings"], review))
            for field in ("company", "company_metrics", "portfolio", "gate", "ai_guard_errors"):
                self.assertEqual(live[field], frozen[field], field)
        self.assertTrue(self.archive["after"]["ai_guard_errors"])

    def test_case_label_compares_all_independent_inputs(self):
        self.assertEqual(reporting.selected_case(self.archive["after"],self.archive),"Locked $210bn inputs")
        changed = copy.deepcopy(self.archive["after"])
        changed["portfolio_settings"]["cost_bp"] = 15
        self.assertEqual(reporting.selected_case(changed,self.archive),"Custom live scenario")

    def test_export_does_not_confuse_prediction_and_result(self):
        text = reporting.experiment_markdown(self.archive)
        self.assertIn("0.77x",text)
        self.assertIn("0.787158",text)
        self.assertIn("1.218227",text)
        self.assertIn("not a statistical confidence interval",text)
        self.assertIn("no new AI review",text)


if __name__ == "__main__":
    print(reporting.NOTICE)
    unittest.main()
