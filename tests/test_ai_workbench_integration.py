
import io
import unittest
from unittest.mock import patch

from src.review_workbench import review_report_interactively


SAMPLE_REPORT = {
    "requires_review": [
        {
            "field": "incident_date",
            "status": "CONFLICT",
            "sources": [
                {
                    "document": "intake_form.txt",
                    "value": "May 12, 2026",
                    "line_number": 5,
                },
                {
                    "document": "incident_report.txt",
                    "value": "May 14, 2026",
                    "line_number": 5,
                },
            ],
        }
    ]
}


class TestAIWorkbenchIntegration(unittest.TestCase):

    @patch("src.review_workbench.save_review")
    @patch("src.review_workbench.generate_follow_up_question")
    @patch("builtins.input")
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_ai_suggestion_appears_in_workbench(
        self, mock_stdout, mock_input, mock_ai, mock_save
    ):
        mock_input.side_effect = [
            "Test Reviewer",
            "2",
            "Dates need confirmation",
        ]

        mock_ai.return_value = (
            "Which incident date can be verified "
            "against the original record?"
        )

        reviews = review_report_interactively(SAMPLE_REPORT)
        output = mock_stdout.getvalue()

        self.assertIn(
            "OPTIONAL AI REVIEW SUGGESTION",
            output
        )

        self.assertIn(
            "Which incident date can be verified",
            output
        )

        self.assertIn(
            "The human reviewer must make the final decision.",
            output
        )

        self.assertEqual(len(reviews), 1)

        self.assertEqual(
            reviews[0].decision,
            "NEEDS FOLLOW-UP"
        )

        mock_ai.assert_called_once_with(
            field="incident_date",
            status="CONFLICT",
            sources=SAMPLE_REPORT["requires_review"][0]["sources"],
        )

        mock_save.assert_called_once()

    @patch("src.review_workbench.save_review")
    @patch("src.review_workbench.generate_follow_up_question")
    @patch("builtins.input")
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_workbench_continues_without_ai_suggestion(
        self, mock_stdout, mock_input, mock_ai, mock_save
    ):
        mock_input.side_effect = [
            "Test Reviewer",
            "2",
            "Dates need confirmation",
        ]

        mock_ai.return_value = None

        reviews = review_report_interactively(SAMPLE_REPORT)
        output = mock_stdout.getvalue()

        self.assertNotIn(
            "OPTIONAL AI REVIEW SUGGESTION",
            output
        )

        self.assertEqual(len(reviews), 1)

        self.assertEqual(
            reviews[0].decision,
            "NEEDS FOLLOW-UP"
        )

        mock_save.assert_called_once()


if __name__ == "__main__":
    unittest.main()
