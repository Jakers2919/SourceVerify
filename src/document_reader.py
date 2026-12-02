
from pathlib import Path

from .conflict_detector import CandidateFact, detect_conflicts


def read_document(file_path):
    """Read labeled fields and preserve source line numbers."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Document not found: {path}")

    facts = []

    with path.open("r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):

            line = line.strip()

            if ":" not in line:
                continue

            field, value = line.split(":", 1)

            field = field.strip().lower().replace(" ", "_")
            value = value.strip()

            if not field:
                continue

            facts.append(
                CandidateFact(
                    field=field,
                    value=value,
                    source=path.name,
                    line_number=line_number
                )
            )

    return facts


def analyze_documents(file_paths):
    """Read multiple documents and compare their facts."""

    all_facts = []

    for file_path in file_paths:
        all_facts.extend(read_document(file_path))

    return detect_conflicts(all_facts)


if __name__ == "__main__":

    documents = [
        "data/intake_form.txt",
        "data/incident_report.txt"
    ]

    results = analyze_documents(documents)

    print("\n=== SOURCEVERIFY DOCUMENT ANALYSIS ===")

    for result in results:

        print(f"\n{result['field']}: {result['status']}")

        for fact in result["candidates"]:

            print(
                f"  {fact.source}, "
                f"Line {fact.line_number}: {fact.value}"
            )
