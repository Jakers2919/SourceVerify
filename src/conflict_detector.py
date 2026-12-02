
from dataclasses import dataclass


@dataclass
class CandidateFact:
    field: str
    value: str
    source: str
    line_number: int | None = None


UNCERTAIN_VALUES = {
    "unknown",
    "unclear",
    "not confirmed",
    "unconfirmed",
    "unsure",
    "pending",
    "to be determined",
    "tbd"
}


def detect_conflicts(facts):
    """Detect conflicts, missing information, and uncertain facts."""

    grouped = {}

    for fact in facts:
        grouped.setdefault(fact.field, []).append(fact)

    results = []

    for field, candidates in grouped.items():

        values = [
            fact.value.strip().lower()
            for fact in candidates
        ]

        if any(value == "" for value in values):
            status = "MISSING INFORMATION"

        elif any(value in UNCERTAIN_VALUES for value in values):
            status = "UNCERTAIN"

        elif len(set(values)) > 1:
            status = "CONFLICT"

        elif len(candidates) > 1:
            status = "CONSISTENT"

        else:
            status = "SINGLE SOURCE"

        results.append({
            "field": field,
            "status": status,
            "candidates": candidates
        })

    return results


if __name__ == "__main__":

    sample_facts = [
        CandidateFact("incident_date", "May 12, 2026", "Intake Form"),
        CandidateFact("incident_date", "May 14, 2026", "Incident Report"),
        CandidateFact("location", "Boca Raton", "Intake Form"),
        CandidateFact("location", "Boca Raton", "Incident Report"),
        CandidateFact("witness_name", "John Smith", "Intake Form"),
        CandidateFact("injury_description", "", "Intake Form"),
        CandidateFact("incident_time", "Unknown", "Incident Report")
    ]

    results = detect_conflicts(sample_facts)

    for result in results:
        print(f"\n{result['field']}: {result['status']}")

        for fact in result["candidates"]:
            print(f"  {fact.source}: {fact.value}")
