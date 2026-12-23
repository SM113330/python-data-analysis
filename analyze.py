"""Summarize and validate a CSV of fictional retail sales."""
import argparse
import csv
import json
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

REQUIRED = {"order_id", "category", "quantity", "unit_price"}

def analyze(path):
    totals = defaultdict(lambda: Decimal("0.00"))
    seen = set()
    rejected = []
    count = 0
    with open(path, newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        if not REQUIRED.issubset(reader.fieldnames or []):
            raise ValueError("Missing required CSV columns")
        for line, row in enumerate(reader, start=2):
            try:
                order = (row["order_id"] or "").strip()
                category = (row["category"] or "").strip()
                quantity = int(row["quantity"])
                price = Decimal(row["unit_price"])
                if not order or not category or quantity <= 0 or not price.is_finite() or price < 0:
                    raise ValueError("Invalid order fields")
                if order in seen:
                    raise ValueError("Duplicate order ID")
                amount = (quantity * price).quantize(Decimal("0.01"))
            except (ValueError, TypeError, InvalidOperation) as exc:
                rejected.append({"line": line, "reason": str(exc)})
                continue
            seen.add(order)
            count += 1
            totals[category] += amount
    return {
        "accepted_rows": count,
        "rejected_rows": rejected,
        "total_revenue": str(sum(totals.values(), Decimal("0.00"))),
        "revenue_by_category": {k: str(v) for k, v in sorted(totals.items())},
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--output", type=Path, help="Optional JSON report path")
    args = parser.parse_args()
    try:
        report = json.dumps(analyze(args.csv_file), indent=2)
        if args.output:
            args.output.write_text(report + "\n", encoding="utf-8")
        else:
            print(report)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Error: {exc}\n")

if __name__ == "__main__":
    main()
