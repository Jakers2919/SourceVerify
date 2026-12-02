
import json
from pathlib import Path
from datetime import datetime, timezone
from dataclasses import asdict


def export_case_report(report, reviews, output_path="data/case_report.json"):
    """Export analysis results and human review decisions."""

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    review_records = [asdict(review) for review in reviews]

    case_report = {
        "report_type": "SourceVerify Case Review",
        "exported_at": datetime.now(timezone.utc).isoformat(),
        "analysis": report,
        "human_reviews": review_records,
        "summary": {
            "total_fields": report["total_fields"],
            "fields_requiring_review": len(report["requires_review"]),
            "matching_fields": len(report["verified_matches"]),
            "single_source_fields": len(report["single_source_fields"]),
            "review_decisions_recorded": len(review_records)
        }
    }

    with output.open("w", encoding="utf-8") as file:
        json.dump(case_report, file, indent=4)

    return output
