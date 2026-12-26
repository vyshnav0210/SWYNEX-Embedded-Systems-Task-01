"""Task 01: virtual sensor interface. Standard library only."""
import argparse
import csv
import json
import math
from datetime import datetime
from pathlib import Path

FIELDS = ("sample_id", "timestamp", "sensor", "value", "threshold", "status")
UNITS = {"temperature": "°C", "voltage": "V", "current": "A"}
STATUSES = {"open", "pending", "closed"}
OUTPUT_FIELDS = FIELDS + ("unit", "threshold_result")


def load_records(path):
    """Read a CSV with the documented header or a JSON array."""
    if path.suffix.lower() == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None:
                raise ValueError("empty input")
            if len(reader.fieldnames) != len(FIELDS) or set(reader.fieldnames) != set(FIELDS):
                raise ValueError("CSV header must contain exactly the six input fields")
            return list(reader)
    if path.suffix.lower() == ".json":
        content = json.loads(path.read_text(encoding="utf-8-sig"))
        if not isinstance(content, list):
            raise ValueError("JSON input must be an array")
        return content
    raise ValueError("input must be .csv or .json")


def finite_number(value, field):
    if isinstance(value, bool) or not isinstance(value, (str, int, float)):
        raise ValueError(f"{field} must be a finite number")
    try:
        number = float(value)
    except (ValueError, OverflowError):
        raise ValueError(f"{field} must be a finite number") from None
    if not math.isfinite(number):
        raise ValueError(f"{field} must be a finite number")
    return number


def validate(record):
    """Check the contract without silently filling or replacing input values."""
    if not isinstance(record, dict) or set(record) != set(FIELDS):
        raise ValueError("record must contain exactly the six input fields")
    for field in FIELDS:
        if record[field] is None or (isinstance(record[field], str) and not record[field].strip()):
            raise ValueError(f"{field} is missing or empty")
    for field in ("sample_id", "timestamp", "sensor", "status"):
        if not isinstance(record[field], str):
            raise ValueError(f"{field} must be text")
    try:
        stamp = datetime.fromisoformat(record["timestamp"].replace("Z", "+00:00"))
        if stamp.tzinfo is None or "T" not in record["timestamp"]:
            raise ValueError
    except ValueError:
        raise ValueError("timestamp must be ISO date/time with timezone") from None
    if record["sensor"] not in UNITS:
        raise ValueError("unsupported sensor")
    if record["status"] not in STATUSES:
        raise ValueError("unsupported status")
    value = finite_number(record["value"], "value")
    threshold = finite_number(record["threshold"], "threshold")
    return value, threshold


def process(records):
    if not records:
        raise ValueError("empty input")
    output = []
    for index, record in enumerate(records, start=1):
        try:
            value, threshold = validate(record)
        except ValueError as exc:
            raise ValueError(f"record {index}: {exc}") from None
        output.append({**record, "unit": UNITS[record["sensor"]],
                       "threshold_result": "ABOVE" if value > threshold else "AT_THRESHOLD" if value == threshold else "BELOW"})
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        if args.input.resolve() == args.output.resolve():
            raise ValueError("input and output paths must differ")
        results = process(load_records(args.input))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=OUTPUT_FIELDS)
            writer.writeheader()
            writer.writerows(results)
        print(f"Accepted {len(results)} records; wrote {args.output}")
        return 0
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
