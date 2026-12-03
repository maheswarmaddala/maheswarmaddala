"""Validate transit-stop CSV data using synthetic sample data."""

import argparse
import csv
from pathlib import Path

REQUIRED_COLUMNS = ("stop_id", "stop_name", "latitude", "longitude", "route_id")

def validate_transit_csv(file_path):
    issues = []
    seen_ids = set()
    with file_path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            return ["CSV is empty or has no header row."]
        missing = [col for col in REQUIRED_COLUMNS if col not in reader.fieldnames]
        if missing:
            return ["Missing columns: " + ", ".join(missing)]
        for row_number, row in enumerate(reader, start=2):
            for column in REQUIRED_COLUMNS:
                if not (row.get(column) or "").strip():
                    issues.append(f"Row {row_number}: '{column}' is blank.")
            stop_id = (row.get("stop_id") or "").strip()
            if stop_id:
                if stop_id in seen_ids:
                    issues.append(f"Row {row_number}: duplicate stop_id '{stop_id}'.")
                seen_ids.add(stop_id)
            for column, low, high in (("latitude", -90, 90), ("longitude", -180, 180)):
                raw = (row.get(column) or "").strip()
                if not raw:
                    continue
                try:
                    value = float(raw)
                except ValueError:
                    issues.append(f"Row {row_number}: '{column}' must be numeric.")
                    continue
                if not low <= value <= high:
                    issues.append(
                        f"Row {row_number}: '{column}' value {value} is outside {low} to {high}."
                    )
    return issues

def main():
    parser = argparse.ArgumentParser(description="Check transit-stop CSV data quality.")
    parser.add_argument(
        "csv_file", nargs="?",
        default=str(Path(__file__).with_name("sample_stops.csv")),
        help="Path to a transit-stop CSV file."
    )
    args = parser.parse_args()
    try:
        issues = validate_transit_csv(Path(args.csv_file))
    except OSError as error:
        print("Could not read file:", error)
        return
    if not issues:
        print("Validation passed. No issues found.")
    else:
        print(f"Found {len(issues)} data-quality issue(s):")
        for issue in issues:
            print("-", issue)

if __name__ == "__main__":
    main()
