import argparse
import json
from pathlib import Path

from classifier import classify_complaint

from database import (
    DB_PATH,
    create_table,
    save_complaint,
    get_all_complaints
)


# Output folder
OUTPUT_DIR = Path(__file__).parent / "outputs"


def main():
    parser = argparse.ArgumentParser(
        description="Classify and track maintenance complaints."
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="Display all saved maintenance complaints.",
    )
    args = parser.parse_args()

    # Create SQL table
    create_table()

    if args.list:
        view_complaints()
        return

    # Create output folder
    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    print("=" * 55)
    print("       INTELLIGENT MAINTENANCE AGENT")
    print("=" * 55)

    # Accept user complaint
    complaint = input(
        "\nEnter maintenance complaint: "
    ).strip()

    if not complaint:

        print("\nPlease enter a valid complaint.")

        return

    try:

        # Send complaint to Groq AI
        print("\nAnalyzing complaint using Groq AI...")

        result = classify_complaint(complaint)

        # Save result in SQLite
        record_id = save_complaint(result)

        # Convert result into JSON
        json_output = json.dumps(
            result,
            indent=4
        )

        # Display result
        print("\n" + "=" * 55)

        print("       MAINTENANCE ANALYSIS RESULT")

        print("=" * 55)

        print(json_output)

        # Save JSON into output file
        output_file = (
            OUTPUT_DIR / "sample_output.json"
        )

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(json_output)

        print("\n" + "=" * 55)

        print("Complaint successfully processed!")

        print("Database Record ID:", record_id)

        print("Database:", DB_PATH.resolve())

        print("JSON Output:", output_file)

        print("=" * 55)

    except Exception as error:

        print("\nError:", error)


def view_complaints():

    records = get_all_complaints()

    print("\nALL MAINTENANCE COMPLAINTS")

    print("-" * 80)

    if not records:
        print("No maintenance complaints have been saved.")
        return

    for record in records:

        print("ID:", record[0])

        print("Complaint:", record[1])

        print("Category:", record[2])

        print("Priority:", record[3])

        print("Created At:", record[4])

        print("Explanation:", record[5])

        print("-" * 80)


if __name__ == "__main__":

    main()

    # Uncomment below to display saved database records
    # view_complaints()