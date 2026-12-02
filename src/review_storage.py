
import json
from dataclasses import asdict
from pathlib import Path

from .human_review import ReviewDecision, record_review


DEFAULT_REVIEW_FILE = Path("data/review_history.json")


def save_review(review: ReviewDecision, file_path=DEFAULT_REVIEW_FILE):
    """Append a human review decision to a JSON history file."""

    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.exists():
        with path.open("r", encoding="utf-8") as file:
            history = json.load(file)

        if not isinstance(history, list):
            raise ValueError("Review history must be a JSON list.")
    else:
        history = []

    history.append(asdict(review))

    with path.open("w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

    return path


def load_reviews(file_path=DEFAULT_REVIEW_FILE):
    """Load previously saved review decisions."""

    path = Path(file_path)

    if not path.exists():
        return []

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


if __name__ == "__main__":
    review = record_review(
        field="incident_date",
        reviewer="Intake Specialist",
        decision="NEEDS FOLLOW-UP",
        explanation="The intake form and incident report disagree."
    )

    saved_path = save_review(review)

    print(f"Review saved to: {saved_path}")
    print(f"Total saved reviews: {len(load_reviews())}")
