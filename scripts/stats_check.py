#!/usr/bin/env python3
"""Validate run/data.json and print a table with computed changes.

Usage: python stats_check.py run/data.json
It checks completeness and arithmetic. It cannot check that a source says what you claim.
"""
import datetime
import json
import sys

REQUIRED = ("id", "claim", "value", "unit", "place", "year", "kind", "tier", "sources")


def change(value, year, old_value, old_year):
    """Return (percent change, compound annual rate), or None where undefined."""
    if old_value == 0:
        return None, None
    percent = (value - old_value) / abs(old_value) * 100
    years = year - old_year
    annual = ((value / old_value) ** (1 / years) - 1) * 100 if years > 0 and value > 0 and old_value > 0 else None
    return percent, annual


def check(rows, today=None):
    today = today or datetime.date.today().year
    errors, warnings, table = [], [], []
    for number, row in enumerate(rows, 1):
        name = row.get("id") or f"row {number}"
        missing = [k for k in REQUIRED if row.get(k) in (None, "", [])]
        if missing:
            errors.append(f"{name}: missing {', '.join(missing)}")
            continue
        sources = set(row["sources"])
        if row["kind"] not in ("count", "estimate", "projection"):
            errors.append(f"{name}: bad kind")
        if row["tier"] not in ("primary", "institution", "secondary"):
            errors.append(f"{name}: bad tier")
        if not all(s.startswith(("http://", "https://")) for s in sources):
            errors.append(f"{name}: every source needs a URL")
        if row["tier"] == "secondary" and len(sources) < 2:
            errors.append(f"{name}: secondary figure needs two sources")
        if today - row["year"] > 3:
            warnings.append(f"{name}: data from {row['year']}, look for a newer release")
        trend = ""
        old = row.get("compare")
        if old:
            percent, annual = change(row["value"], row["year"], old["value"], old["year"])
            if percent is not None:
                trend = f"{percent:+.1f}% since {old['year']}"
                if annual is not None:
                    trend += f" ({annual:+.1f}% a year)"
        table.append(f"| {name} | {row['claim']} | {row['value']:,} {row['unit']} | {row['year']} {row['kind']} | {trend} |")
    return errors, warnings, table


def main():
    try:
        with open(sys.argv[1], encoding="utf-8") as handle:
            errors, warnings, table = check(json.load(handle))
    except (IndexError, OSError, ValueError, TypeError, KeyError, AttributeError) as error:
        print(f"error: {error!r}")
        sys.exit(2)
    print("| ID | Claim | Value | Period | Change |\n|---|---|---|---|---|", *table, sep="\n")
    for line in errors:
        print("ERROR", line)
    for line in warnings:
        print("WARN", line)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
