
import io
import json
import os
import unittest
from unittest.mock import patch

from src.ai_review_assistant import generate_follow_up_question


SAMPLE_SOURCES = [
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
]


class FakeResponse:
    def __init__(self, data):
        self.data = data

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def read(self, *args):
        return json.dumps(self.data).encode("utf-8")


class TestAIReviewAssistant(unittest.TestCase):

    @patch.dict(os.environ, {}, clear=True)
    def test_ai_disabled_by_default(self):
        result = generate_follow_up_question(
            "incident_date", "CONFLICT", SAMPLE_SOURCES
        )
        self.assertIsNone(result)

    @patch.dict(
        os.environ,
        {"SOURCEVERIFY_ENABLE_AI": "1"},
        clear=True,
    )
    def test_missing_api_key(self):
        with patch("sys.stdout", new_callable=io.StringIO):
            result = generate_follow_up_question(
                "incident_date", "CONFLICT", SAMPLE_SOURCES
            )
        self.assertIsNone(result)

    @patch.dict(
        os.environ,
        {
            "SOURCEVERIFY_ENABLE_AI": "1",
            "OPENAI_API_KEY": "test-key",
        },
        clear=True,
    )
    @patch("src.ai_review_assistant.request.urlopen")
    def test_successful_ai_suggestion(self, mock_urlopen):
        mock_urlopen.return_value = FakeResponse({
            "output": [
                {
                    "type": "message",
                    "content": [
                        {
                            "type": "output_text",
                            "text": "Which incident date can be verified?",
                        }
                    ],
                }
            ]
        })

        result = generate_follow_up_question(
            "incident_date", "CONFLICT", SAMPLE_SOURCES
        )

        self.assertEqual(
            result,
            "Which incident date can be verified?",
        )
        mock_urlopen.assert_called_once()

    @patch.dict(
        os.environ,
        {
            "SOURCEVERIFY_ENABLE_AI": "1",
            "OPENAI_API_KEY": "test-key",
        },
        clear=True,
    )
    @patch("src.ai_review_assistant.request.urlopen")
    def test_empty_ai_response(self, mock_urlopen):
        mock_urlopen.return_value = FakeResponse({
            "output": []
        })

        result = generate_follow_up_question(
            "incident_date", "CONFLICT", SAMPLE_SOURCES
        )

        self.assertIsNone(result)

    @patch.dict(
        os.environ,
        {
            "SOURCEVERIFY_ENABLE_AI": "1",
            "OPENAI_API_KEY": "test-key",
        },
        clear=True,
    )
    @patch("src.ai_review_assistant.request.urlopen")
    def test_api_request_uses_synthetic_evidence(self, mock_urlopen):
        mock_urlopen.return_value = FakeResponse({
            "output": [
                {
                    "type": "message",
                    "content": [
                        {
                            "type": "output_text",
                            "text": "Can the original record confirm the date?",
                        }
                    ],
                }
            ]
        })

        generate_follow_up_question(
            "incident_date", "CONFLICT", SAMPLE_SOURCES
        )

        http_request = mock_urlopen.call_args.args[0]
        payload = json.loads(http_request.data.decode("utf-8"))

        self.assertEqual(payload["store"], False)
        self.assertEqual(payload["model"], "gpt-4.1-mini")
        self.assertEqual(payload["max_output_tokens"], 120)
        self.assertIn("incident_date", payload["input"])
        self.assertIn("May 12, 2026", payload["input"])
        self.assertIn("May 14, 2026", payload["input"])


if __name__ == "__main__":
    unittest.main()
