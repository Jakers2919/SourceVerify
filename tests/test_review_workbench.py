
import unittest
from unittest.mock import patch

from src.review_workbench import review_report_interactively


class TestReviewWorkbench(unittest.TestCase):

    def setUp(self):
        self.report = {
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
            ]
        }

    @patch("src.review_workbench.save_review")
    @patch("builtins.input", side_effect=[
        "Test Reviewer",
        "2",
        "Dates conflict between documents"
    ])
    def test_follow_up_decision(self, mock_input, mock_save):
        reviews = review_report_interactively(self.report)

        self.assertEqual(len(reviews), 1)
        self.assertEqual(reviews[0].decision, "NEEDS FOLLOW-UP")
        self.assertEqual(reviews[0].reviewer, "Test Reviewer")
        mock_save.assert_called_once()

    @patch("src.review_workbench.save_review")
    @patch("builtins.input", side_effect=[
        "Attorney",
        "1",
        "May 12, 2026",
        "Date verified against supporting evidence"
    ])
    def test_approval_decision(self, mock_input, mock_save):
        reviews = review_report_interactively(self.report)

        self.assertEqual(reviews[0].decision, "APPROVED")
        self.assertEqual(reviews[0].approved_value, "May 12, 2026")
        mock_save.assert_called_once()

    @patch("src.review_workbench.save_review")
    @patch("builtins.input", side_effect=[
        "Attorney",
        "3",
        "Information cannot be verified"
    ])
    def test_rejected_decision(self, mock_input, mock_save):
        reviews = review_report_interactively(self.report)

        self.assertEqual(reviews[0].decision, "REJECTED")
        mock_save.assert_called_once()

    @patch("builtins.input")
    def test_no_review_required(self, mock_input):
        reviews = review_report_interactively({
            "requires_review": []
        })

        self.assertEqual(reviews, [])
        mock_input.assert_not_called()

    @patch("src.review_workbench.save_review")
    @patch("builtins.input", side_effect=[
        "",
        "Test Reviewer",
        "9",
        "2",
        "",
        "Needs confirmation"
    ])
    def test_invalid_inputs_reprompt(self, mock_input, mock_save):
        reviews = review_report_interactively(self.report)

        self.assertEqual(len(reviews), 1)
        self.assertEqual(reviews[0].decision, "NEEDS FOLLOW-UP")
        self.assertEqual(reviews[0].explanation, "Needs confirmation")
        mock_save.assert_called_once()


if __name__ == "__main__":
    unittest.main()
