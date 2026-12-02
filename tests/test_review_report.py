
import unittest

from src.conflict_detector import CandidateFact
from src.review_report import generate_review_report


class TestReviewReport(unittest.TestCase):

    def setUp(self):
        self.facts = [
            CandidateFact("incident_date", "May 12, 2026", "Intake Form"),
            CandidateFact("incident_date", "May 14, 2026", "Incident Report"),
            CandidateFact("location", "Boca Raton", "Intake Form"),
            CandidateFact("location", "Boca Raton", "Incident Report"),
            CandidateFact("witness_name", "John Smith", "Intake Form"),
            CandidateFact("injury_description", "", "Intake Form"),
            CandidateFact("incident_time", "Unknown", "Incident Report")
        ]

    def test_total_fields(self):
        report = generate_review_report(self.facts)
        self.assertEqual(report["total_fields"], 5)

    def test_review_flags(self):
        report = generate_review_report(self.facts)
        self.assertEqual(len(report["requires_review"]), 3)

    def test_matching_information(self):
        report = generate_review_report(self.facts)
        self.assertEqual(len(report["verified_matches"]), 1)

    def test_source_traceability(self):
        report = generate_review_report(self.facts)
        conflict = report["requires_review"][0]

        self.assertEqual(conflict["field"], "incident_date")
        self.assertEqual(conflict["sources"][0]["document"], "Intake Form")
        self.assertEqual(conflict["sources"][1]["document"], "Incident Report")

    def test_single_source(self):
        report = generate_review_report(self.facts)
        self.assertEqual(len(report["single_source_fields"]), 1)


if __name__ == "__main__":
    unittest.main()
