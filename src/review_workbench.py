
from .human_review import record_review
from .review_storage import save_review


def review_report_interactively(report):
    """Let a reviewer evaluate flagged facts and record decisions."""

    reviews = []
    fields = report["requires_review"]

    if not fields:
        print("\nNo fields require human review.")
        return reviews

    print("\n=== SOURCEVERIFY HUMAN REVIEW WORKBENCH ===")

    reviewer = input("\nEnter reviewer name: ").strip()

    while not reviewer:
        print("Reviewer name is required.")
        reviewer = input("Enter reviewer name: ").strip()

    for item in fields:

        print(f"\nField: {item['field']}")
        print(f"Status: {item['status']}")

        for source in item["sources"]:

            document = source["document"]
            value = source["value"]
            line_number = source.get("line_number")

            if line_number is not None:
                print(
                    f"  {document}, Line {line_number}: {value}"
                )
            else:
                print(f"  {document}: {value}")

        print("\nChoose a decision:")
        print("1. APPROVED")
        print("2. NEEDS FOLLOW-UP")
        print("3. REJECTED")

        choice = input("Enter 1, 2, or 3: ").strip()

        while choice not in ["1", "2", "3"]:
            print("Invalid choice. Please enter 1, 2, or 3.")
            choice = input("Enter 1, 2, or 3: ").strip()

        decisions = {
            "1": "APPROVED",
            "2": "NEEDS FOLLOW-UP",
            "3": "REJECTED"
        }

        decision = decisions[choice]

        approved_value = ""

        if decision == "APPROVED":

            approved_value = input(
                "Enter approved value: "
            ).strip()

            while not approved_value:
                print("Approved value is required.")
                approved_value = input(
                    "Enter approved value: "
                ).strip()

        explanation = input("Enter explanation: ").strip()

        while not explanation:
            print("Explanation is required.")
            explanation = input("Enter explanation: ").strip()

        review = record_review(
            field=item["field"],
            reviewer=reviewer,
            decision=decision,
            explanation=explanation,
            approved_value=approved_value
        )

        save_review(review)
        reviews.append(review)

        print("Review decision saved.")

    print(f"\nCompleted {len(reviews)} review decisions.")

    return reviews
