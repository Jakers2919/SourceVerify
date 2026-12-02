
import json
import tempfile
import unittest
from pathlib import Path

from src.human_review import record_review
from src.report_exporter import export_case_report


class TestReportExporter(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.output_path = (
            Path(self.temp_dir.name) / "reports" / "case_report.json"
        )

        self.report = {
            "generated_at": "2026-12-02T12:00:00+00:00",
            "total_fields": 2,
            "requires_review": [
                {
                    "field": "incident_date",
                    "status": "CONFLICT",
                    "sources": [
                        {
                            "document": "intake_form.txt",
                            "value": "May 12, 2026"
                        },
                        {
                            "document": "incident_report.txt",
                            "value": "May 14, 2026"
                        }
                    ]
                }
            ],
            "verified_matches": [
                {
                    "field": "location",
                    "status": "CONSISTENT",
                    "sources": [
                        {
                            "document": "intake_form.txt",
                            "value": "Boca Raton"
                        },
                        {
                            "document": "incident_report.txt",
                            "value": "Boca Raton"
                        }
                    ]
                }
            ],
            "single_source_fields": []
        }

        self.review = record_review(
            field="incident_date",
            reviewer="Test Reviewer",
            decision="NEEDS FOLLOW-UP",
            explanation="The incident dates do not match."
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def export_and_read(self):
        export_case_report(
            self.report,
            [self.review],
            self.output_path
        )

        with self.output_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def test_creates_report_file(self):
        result = export_case_report(
            self.report,
            [self.review],
            self.output_path
        )

        self.assertEqual(result, self.output_path)
        self.assertTrue(self.output_path.exists())

    def test_preserves_source_evidence(self):
        data = self.export_and_read()

        sources = data["analysis"]["requires_review"][0]["sources"]

        self.assertEqual(sources[0]["document"], "intake_form.txt")
        self.assertEqual(sources[0]["value"], "May 12, 2026")
        self.assertEqual(sources[1]["value"], "May 14, 2026")

    def test_preserves_human_review(self):
        data = self.export_and_read()

        review = data["human_reviews"][0]

        self.assertEqual(review["reviewer"], "Test Reviewer")
        self.assertEqual(review["decision"], "NEEDS FOLLOW-UP")
        self.assertEqual(review["field"], "incident_date")

    def test_summary_counts(self):
        data = self.export_and_read()

        summary = data["summary"]

        self.assertEqual(summary["total_fields"], 2)
        self.assertEqual(summary["fields_requiring_review"], 1)
        self.assertEqual(summary["matching_fields"], 1)
        self.assertEqual(summary["review_decisions_recorded"], 1)

    def test_export_timestamp(self):
        data = self.export_and_read()

        self.assertIn("exported_at", data)
        self.assertTrue(data["exported_at"])


if __name__ == "__main__":
    unittest.main()
