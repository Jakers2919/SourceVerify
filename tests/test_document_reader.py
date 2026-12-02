
import unittest
import tempfile
from pathlib import Path

from src.document_reader import read_document, analyze_documents


class TestDocumentReader(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp_dir.name)

        self.intake = self.folder / "intake.txt"
        self.report = self.folder / "report.txt"

        self.intake.write_text(
            "Client Name: John Smith\n"
            "Incident Date: May 12, 2026\n"
            "Location: Boca Raton\n"
            "Injury Description:\n",
            encoding="utf-8"
        )

        self.report.write_text(
            "Client Name: John Smith\n"
            "Incident Date: May 14, 2026\n"
            "Location: Boca Raton\n"
            "Injury Description: Back pain\n",
            encoding="utf-8"
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_reads_fields(self):
        facts = read_document(self.intake)

        self.assertEqual(len(facts), 4)
        self.assertEqual(facts[0].field, "client_name")
        self.assertEqual(facts[0].value, "John Smith")

    def test_preserves_source(self):
        facts = read_document(self.intake)

        self.assertEqual(facts[0].source, "intake.txt")

    def test_detects_document_conflict(self):
        results = analyze_documents([self.intake, self.report])

        statuses = {
            result["field"]: result["status"]
            for result in results
        }

        self.assertEqual(statuses["incident_date"], "CONFLICT")
        self.assertEqual(statuses["location"], "CONSISTENT")

    def test_detects_missing_information(self):
        results = analyze_documents([self.intake, self.report])

        statuses = {
            result["field"]: result["status"]
            for result in results
        }

        self.assertEqual(
            statuses["injury_description"],
            "MISSING INFORMATION"
        )

    def test_missing_document_raises_error(self):
        missing = self.folder / "missing.txt"

        with self.assertRaises(FileNotFoundError):
            read_document(missing)


if __name__ == "__main__":
    unittest.main()
