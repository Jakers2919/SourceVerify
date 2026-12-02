
import unittest

from src.conflict_detector import CandidateFact, detect_conflicts


class TestConflictDetector(unittest.TestCase):

    def test_conflicting_dates(self):
        facts = [
            CandidateFact("incident_date", "May 12, 2026", "Intake Form"),
            CandidateFact("incident_date", "May 14, 2026", "Incident Report")
        ]

        results = detect_conflicts(facts)

        self.assertEqual(results[0]["status"], "CONFLICT")

    def test_matching_locations(self):
        facts = [
            CandidateFact("location", "Boca Raton", "Intake Form"),
            CandidateFact("location", "Boca Raton", "Incident Report")
        ]

        results = detect_conflicts(facts)

        self.assertEqual(results[0]["status"], "CONSISTENT")

    def test_single_source(self):
        facts = [
            CandidateFact("witness_name", "John Smith", "Intake Form")
        ]

        results = detect_conflicts(facts)

        self.assertEqual(results[0]["status"], "SINGLE SOURCE")

    def test_missing_information(self):
        facts = [
            CandidateFact("injury_description", "", "Intake Form")
        ]

        results = detect_conflicts(facts)

        self.assertEqual(results[0]["status"], "MISSING INFORMATION")

    def test_uncertain_information(self):
        facts = [
            CandidateFact("incident_time", "Unknown", "Incident Report")
        ]

        results = detect_conflicts(facts)

        self.assertEqual(results[0]["status"], "UNCERTAIN")


if __name__ == "__main__":
    unittest.main()
