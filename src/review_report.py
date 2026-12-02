
import json
from datetime import datetime, timezone

from .conflict_detector import CandidateFact, detect_conflicts


def generate_review_report(facts):
    """Generate a source-linked document review report."""

    results = detect_conflicts(facts)

    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_fields": len(results),
        "requires_review": [],
        "verified_matches": [],
        "single_source_fields": []
    }

    for result in results:

        field_record = {
            "field": result["field"],
            "status": result["status"],
            "sources": []
        }

        for fact in result["candidates"]:

            field_record["sources"].append({
                "document": fact.source,
                "value": fact.value,
                "line_number": fact.line_number
            })

        if result["status"] in [
            "CONFLICT",
            "MISSING INFORMATION",
            "UNCERTAIN"
        ]:
            report["requires_review"].append(field_record)

        elif result["status"] == "CONSISTENT":
            report["verified_matches"].append(field_record)

        elif result["status"] == "SINGLE SOURCE":
            report["single_source_fields"].append(field_record)

    return report


if __name__ == "__main__":

    sample_facts = [
        CandidateFact(
            "incident_date",
            "May 12, 2026",
            "Intake Form",
            line_number=4
        ),
        CandidateFact(
            "incident_date",
            "May 14, 2026",
            "Incident Report",
            line_number=4
        ),
        CandidateFact(
            "location",
            "Boca Raton",
            "Intake Form",
            line_number=5
        ),
        CandidateFact(
            "location",
            "Boca Raton",
            "Incident Report",
            line_number=5
        ),
        CandidateFact(
            "witness_name",
            "John Smith",
            "Intake Form",
            line_number=6
        ),
        CandidateFact(
            "injury_description",
            "",
            "Intake Form",
            line_number=7
        ),
        CandidateFact(
            "incident_time",
            "Unknown",
            "Incident Report",
            line_number=8
        )
    ]

    report = generate_review_report(sample_facts)

    print(json.dumps(report, indent=4))
