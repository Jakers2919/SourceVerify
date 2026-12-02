
import unittest
import tempfile
from pathlib import Path

from src.human_review import record_review
from src.review_storage import save_review, load_reviews


class TestReviewStorage(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = Path(self.temp_dir.name) / "reviews.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_empty_history(self):
        history = load_reviews(self.file_path)
        self.assertEqual(history, [])

    def test_save_review(self):
        review = record_review(
            field="incident_date",
            reviewer="Intake Specialist",
            decision="NEEDS FOLLOW-UP",
            explanation="Dates do not match."
        )

        save_review(review, self.file_path)

        history = load_reviews(self.file_path)

        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["field"], "incident_date")
        self.assertEqual(history[0]["decision"], "NEEDS FOLLOW-UP")

    def test_multiple_reviews(self):
        first_review = record_review(
            field="incident_date",
            reviewer="Intake Specialist",
            decision="NEEDS FOLLOW-UP",
            explanation="Dates do not match."
        )

        second_review = record_review(
            field="location",
            reviewer="Attorney",
            decision="APPROVED",
            explanation="Location confirmed.",
            approved_value="Boca Raton"
        )

        save_review(first_review, self.file_path)
        save_review(second_review, self.file_path)

        history = load_reviews(self.file_path)

        self.assertEqual(len(history), 2)
        self.assertEqual(history[1]["approved_value"], "Boca Raton")

    def test_review_timestamp_saved(self):
        review = record_review(
            field="incident_time",
            reviewer="Intake Specialist",
            decision="NEEDS FOLLOW-UP",
            explanation="Time is unknown."
        )

        save_review(review, self.file_path)

        history = load_reviews(self.file_path)

        self.assertEqual(
            history[0]["reviewed_at"],
            review.reviewed_at
        )


if __name__ == "__main__":
    unittest.main()
