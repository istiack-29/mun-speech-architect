#!/usr/bin/env python3
"""Decide whether a speech passes.

Usage: python score_gate.py run/round-1 --speech run/speech.md
       python score_gate.py --hash run/speech.md

Pass: all five judges present, weighted score 9.0 or more, no judge below 8,
no critical issue and no open objection. With --speech, every judge must have scored that exact text.
Exit code 0 pass, 1 revise, 2 bad input, 3 stop (round limit or no progress).
"""
import argparse
import hashlib
import json
import pathlib
import re
import sys

WEIGHTS = {"policy": 30, "argument": 25, "evidence": 20, "oratory": 15, "procedure": 10}


def digest(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()[:12]


def gate(reports, sha=None):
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
        if sha and report.get("speech_sha") != sha:
            raise ValueError(f"{name} did not score the current speech")
        objections = report.get("objections")
        if not isinstance(objections, list):
            raise ValueError(f"{name} must give an 'objections' list")
        for item in objections:
            status = item.get("status")
            if status not in ("open", "resolved", "withdrawn"):
                raise ValueError(f"{name} has a bad objection status: {status!r}")
            if status == "open":
                problems.append(f"{name} open {item.get('id')}: {item.get('issue')}")
        total += score * weight
        if score < 8:
            problems.append(f"{name} scored {score}, below 8")
        problems += [f"{name} critical: {issue}" for issue in critical]
    overall = total / 100
    if overall < 9:
        problems.append(f"overall {overall:.2f}, below 9")
    return {"overall": round(overall, 2), "passed": not problems, "problems": problems}


def should_stop(history, limit=8):
    """history: overall scores, oldest first."""
    stalled = len(history) >= 3 and max(history[-2:]) <= max(history[:-2])
    return len(history) >= limit or stalled


def load(folder):
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in folder.glob("*.json")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?")
    parser.add_argument("--speech")
    parser.add_argument("--hash", dest="hash_file")
    args = parser.parse_args()
    try:
        if args.hash_file:
            print(digest(args.hash_file))
            return
        if not args.folder:
            raise ValueError("give a round folder, for example run/round-1")
        folder = pathlib.Path(args.folder).resolve()
        result = gate(load(folder), digest(args.speech) if args.speech else None)
        match = re.fullmatch(r"round-(\d+)", folder.name)
        if match and not result["passed"]:
            earlier = [gate(load(folder.parent / f"round-{i}"))["overall"] for i in range(1, int(match[1]))]
            result["stop"] = should_stop(earlier + [result["overall"]])
    except (ValueError, AttributeError, OSError) as error:
        print(f"error: {error}")
        sys.exit(2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if result["passed"] else 3 if result.get("stop") else 1)


if __name__ == "__main__":
    main()
