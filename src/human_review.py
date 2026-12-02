
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import json


@dataclass
class ReviewDecision:
    field: str
    reviewer: str
    decision: str
    explanation: str
    approved_value: str
    reviewed_at: str


VALID_DECISIONS = {
    "APPROVED",
    "NEEDS FOLLOW-UP",
    "REJECTED"
}


def record_review(field, reviewer, decision, explanation, approved_value=""):
    """Record a human review decision without changing source documents."""

    if not field.strip():
        raise ValueError("A field name is required.")

    if not reviewer.strip():
        raise ValueError("A reviewer name is required.")

    if decision not in VALID_DECISIONS:
        raise ValueError("Invalid review decision.")

    if not explanation.strip():
        raise ValueError("A review explanation is required.")

    if decision == "APPROVED" and not approved_value.strip():
        raise ValueError("An approved value is required.")

    return ReviewDecision(
        field=field,
        reviewer=reviewer,
        decision=decision,
        explanation=explanation,
        approved_value=approved_value,
        reviewed_at=datetime.now(timezone.utc).isoformat()
    )


if __name__ == "__main__":

    review = record_review(
        field="incident_date",
        reviewer="Intake Specialist",
        decision="NEEDS FOLLOW-UP",
        explanation="Intake form and incident report contain different dates."
    )

    print(json.dumps(asdict(review), indent=4))
