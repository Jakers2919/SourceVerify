
import unittest

from src.human_review import record_review


class TestHumanReview(unittest.TestCase):

    def test_valid_follow_up(self):
        review = record_review(
            field="incident_date",
            reviewer="Intake Specialist",
            decision="NEEDS FOLLOW-UP",
            explanation="Conflicting dates require verification."
        )

        self.assertEqual(review.decision, "NEEDS FOLLOW-UP")
        self.assertEqual(review.field, "incident_date")
        self.assertTrue(review.reviewed_at)

    def test_valid_approval(self):
        review = record_review(
            field="location",
            reviewer="Attorney",
            decision="APPROVED",
            explanation="Confirmed against source documents.",
            approved_value="Boca Raton"
        )

        self.assertEqual(review.decision, "APPROVED")
        self.assertEqual(review.approved_value, "Boca Raton")

    def test_invalid_decision(self):
        with self.assertRaises(ValueError):
            record_review(
                field="incident_date",
                reviewer="Attorney",
                decision="AUTOMATICALLY APPROVED",
                explanation="Invalid decision."
            )

    def test_missing_reviewer(self):
        with self.assertRaises(ValueError):
            record_review(
                field="incident_date",
                reviewer="",
                decision="NEEDS FOLLOW-UP",
                explanation="Conflicting dates."
            )

    def test_approval_requires_value(self):
        with self.assertRaises(ValueError):
            record_review(
                field="incident_date",
                reviewer="Attorney",
                decision="APPROVED",
                explanation="Reviewed the documents."
            )


if __name__ == "__main__":
    unittest.main()
