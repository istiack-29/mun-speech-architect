#!/usr/bin/env python3
"""Decide whether a speech passes. Usage: python score_gate.py run/round-1

Pass: all five judges present, weighted score 9.0 or more, no judge below 8,
and no critical issue. Exit code 0 pass, 1 revise, 2 bad input.
"""
import json
import pathlib
import sys

WEIGHTS = {"policy": 30, "argument": 25, "evidence": 20, "oratory": 15, "procedure": 10}


def gate(reports):
    total, problems = 0, []
    for name, weight in WEIGHTS.items():
        report = reports.get(name)
        if report is None:
            raise ValueError(f"missing judge: {name}")
        score, critical = report.get("score"), report.get("critical")
        if isinstance(score, bool) or not isinstance(score, (int, float)) or not 0 <= score <= 10:
            raise ValueError(f"bad score from {name}: {score!r}")
        if not isinstance(critical, list):
            raise ValueError(f"{name} must give a 'critical' list")
        total += score * weight
        if score < 8:
            problems.append(f"{name} scored {score}, below 8")
        problems += [f"{name} critical: {issue}" for issue in critical]
    overall = total / 100
    if overall < 9:
        problems.append(f"overall {overall:.2f}, below 9")
    return {"overall": round(overall, 2), "passed": not problems, "problems": problems}


def main():
    try:
        folder = pathlib.Path(sys.argv[1])
        reports = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in folder.glob("*.json")}
        result = gate(reports)
    except (IndexError, ValueError, AttributeError, OSError) as error:
        print(f"error: {error}")
        sys.exit(2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if result["passed"] else 1)


if __name__ == "__main__":
    main()
