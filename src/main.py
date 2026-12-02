
from .document_reader import read_document
from .review_report import generate_review_report
from .review_workbench import review_report_interactively
from .review_storage import load_reviews
from .report_exporter import export_case_report


def run_demo():
    """Run SourceVerify with document ingestion and human review."""

    print("\n=== SOURCEVERIFY ===")
    print("Document Inconsistency Review Prototype\n")

    documents = [
        "data/intake_form.txt",
        "data/incident_report.txt"
    ]

    facts = []

    for document in documents:
        print(f"Reading document: {document}")
        facts.extend(read_document(document))

    report = generate_review_report(facts)

    print("\n=== ANALYSIS SUMMARY ===")
    print(f"Total fields: {report['total_fields']}")
    print(f"Needs review: {len(report['requires_review'])}")
    print(f"Matching fields: {len(report['verified_matches'])}")
    print(f"Single-source fields: {len(report['single_source_fields'])}")

    reviews = review_report_interactively(report)

    print("\n=== FINAL REVIEW SUMMARY ===")

    for review in reviews:
        print(f"\nField: {review.field}")
        print(f"Reviewer: {review.reviewer}")
        print(f"Decision: {review.decision}")
        print(f"Explanation: {review.explanation}")

        if review.approved_value:
            print(f"Approved value: {review.approved_value}")

    exported_path = export_case_report(report, reviews)

    print("\n=== REPORT EXPORT ===")
    print(f"Case report exported to: {exported_path}")

    print(f"\nNew reviews saved: {len(reviews)}")
    print(f"Total stored reviews: {len(load_reviews())}")

    print("\nSourceVerify review session completed.")


if __name__ == "__main__":
    run_demo()
