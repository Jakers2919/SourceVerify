
import json
import tempfile
import unittest
from pathlib import Path

from src.document_reader import read_document
from src.review_report import generate_review_report
from src.report_exporter import export_case_report


class TestSourceTraceability(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp_dir.name)

        self.intake = self.folder / "intake.txt"
        self.incident = self.folder / "incident.txt"

        self.intake.write_text(
            "CASE INTAKE FORM\n"
            "\n"
            "Client Name: John Smith\n"
            "Incident Date: May 12, 2026\n"
            "Location: Boca Raton\n",
            encoding="utf-8"
        )

        self.incident.write_text(
            "INCIDENT REPORT\n"
            "\n"
            "Client Name: John Smith\n"
            "Incident Date: May 14, 2026\n"
            "Location: Boca Raton\n",
            encoding="utf-8"
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_document_reader_captures_line_number(self):
        facts = read_document(self.intake)

        incident_date = next(
            fact for fact in facts
            if fact.field == "incident_date"
        )

        self.assertEqual(incident_date.line_number, 4)
        self.assertEqual(incident_date.source, "intake.txt")

    def test_report_preserves_line_numbers(self):
        facts = (
            read_document(self.intake)
            + read_document(self.incident)
        )

        report = generate_review_report(facts)

        conflict = next(
            item for item in report["requires_review"]
            if item["field"] == "incident_date"
        )

        self.assertEqual(conflict["sources"][0]["line_number"], 4)
        self.assertEqual(conflict["sources"][1]["line_number"], 4)

    def test_export_preserves_line_numbers(self):
        facts = (
            read_document(self.intake)
            + read_document(self.incident)
        )

        report = generate_review_report(facts)

        output = self.folder / "case_report.json"

        export_case_report(report, [], output)

        with output.open("r", encoding="utf-8") as file:
            exported = json.load(file)

        conflict = next(
            item for item in exported["analysis"]["requires_review"]
            if item["field"] == "incident_date"
        )

        self.assertEqual(conflict["sources"][0]["line_number"], 4)
        self.assertEqual(conflict["sources"][1]["line_number"], 4)

    def test_matching_fields_preserve_line_numbers(self):
        facts = (
            read_document(self.intake)
            + read_document(self.incident)
        )

        report = generate_review_report(facts)

        location = next(
            item for item in report["verified_matches"]
            if item["field"] == "location"
        )

        self.assertEqual(location["sources"][0]["line_number"], 5)
        self.assertEqual(location["sources"][1]["line_number"], 5)


if __name__ == "__main__":
    unittest.main()
