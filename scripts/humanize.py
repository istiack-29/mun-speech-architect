#!/usr/bin/env python3
"""Find writing habits line by line, and check that an edit kept the meaning.

Usage: python humanize.py speech.md [--seconds 90] [--wpm 125] [--against original.md] [--json]
Exit 0 clean, 1 something to review, 2 bad input. It flags habits; it does not detect AI.
"""
import argparse
import collections
import json
import pathlib
import re
import sys

from speech_lint import STOCK, analyse, clean

# (name, penalty, pattern, advice)
RULES = [
    ("stock phrase", 8, "|".join(STOCK), "say the plain thing"),
    ("chatbot residue", 25, r"\b(?:i hope this helps|as an ai|certainly!|here(?: is|'s) (?:your|a) (?:speech|draft))", "delete"),
    ("staged run-up", 5, r"\b(?:here'?s the thing|let me be clear|the truth is|make no mistake|the question is simple)\b", "start with the point"),
    ("inflation", 5, r"\b(?:(?:crucial|vital|key) role|serves as|stands as|a stark reminder)\b", "say what it does"),
    ("-ing tail", 4, r",\s+(?:highlighting|underlining|ensuring|showcasing|reflecting|emphasi[sz]ing)\b", "make it its own sentence or cut"),
    ("stacked qualifier", 4, r"\b(?:could potentially|may possibly|might perhaps|somewhat unique)\b", "keep one qualifier"),
    ("dash", 3, r"\u2014|\s\u2013\s|\s--\s", "use a full stop or comma"),
]

GUARDS = {
    "numbers": r"\d+(?:[.,]\d+)*%?|\b(?:one|two|three|four|five|six|seven|eight|nine|ten|twenty|thirty|fifty|hundred|thousand|million|billion|half|double)\b",
    "negations": r"\b(?:not|no|never|none|nor|without|cannot)\b|n't\b",
    "commitment words": r"\b(?:will|shall|must|should|may|might|could|can|would|alleged(?:ly)?|reportedly)\b",
}


def find(text):
    """Return one finding per habit, with its line number."""
    findings, starts = [], []
    for number, line in enumerate(text.replace("\u2019", "'").splitlines(), 1):
        if line.lstrip().startswith(("#", ">")):
            continue
        for name, penalty, pattern, advice in RULES:
            for match in re.finditer(pattern, line, re.IGNORECASE):
                findings.append({"line": number, "rule": name, "text": match[0].strip(), "advice": advice, "penalty": penalty})
        for sentence in re.split(r"(?<=[.?!])\s+", line.strip()):
            if sentence.split():
                starts.append((number, sentence.split()[0].lower()))
    for i in range(2, len(starts)):
        if starts[i][1] == starts[i - 1][1] == starts[i - 2][1]:
            findings.append({"line": starts[i][0], "rule": "repeated opening", "text": starts[i][1],
                             "advice": "keep only if it is deliberate", "penalty": 2})
    return findings


def names(text):
    """Capitalised words that do not start a sentence, plus acronyms."""
    found = set(re.findall(r"\b[A-Z]{2,}\b", text))
    for sentence in re.split(r"(?<=[.?!:])\s+|\n+", text):
        found.update(w for w in re.findall(r"\b[A-Z][a-z]+\b", " ".join(sentence.split()[1:])))
    return found


def drift(before, after):
    """List changes in numbers, names, negations and commitment words."""
    before, after, changes = clean(before), clean(after), []
    for label, pattern in GUARDS.items():
        old, new = (collections.Counter(m.lower() for m in re.findall(pattern, t, re.IGNORECASE)) for t in (before, after))
        for verb, diff in (("removed", old - new), ("added", new - old)):
            if diff:
                changes.append(f"{label} {verb}: {', '.join(sorted(diff.elements()))}")
    for verb, source, other in (("removed", before, after), ("added", after, before)):
        gone = sorted(names(source) - set(re.findall(r"\b\w+\b", other)))
        if gone:
            changes.append(f"names {verb}: {', '.join(gone)}")
    return changes


def report(text, seconds=None, wpm=125, original=None):
    base = analyse(text, seconds, wpm)
    findings = find(text)
    other = [w for w in base["warnings"] if not w.startswith("stock phrase")]
    score = max(0, 100 - sum(f["penalty"] for f in findings) - 5 * len(other))
    return {"words": base["words"], "seconds": base["seconds"], "habit_score": score, "findings": findings,
            "warnings": other, "drift": drift(original, text) if original is not None else []}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--seconds", type=int)
    parser.add_argument("--wpm", type=int, default=125)
    parser.add_argument("--against", help="the text before editing")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        read = lambda p: pathlib.Path(p).read_text(encoding="utf-8")
        result = report(read(args.file), args.seconds, args.wpm, read(args.against) if args.against else None)
    except (OSError, ValueError, ZeroDivisionError) as error:
        print(f"error: {error}")
        sys.exit(2)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"habit score {result['habit_score']}/100 | {result['words']} words, about {result['seconds']}s")
        for f in result["findings"]:
            print(f"  line {f['line']}: {f['rule']} {f['text']!r} -> {f['advice']}")
        for line in result["warnings"]:
            print("  " + line)
        for line in result["drift"]:
            print("  MEANING CHECK " + line)
    sys.exit(1 if result["findings"] or result["warnings"] or result["drift"] else 0)


if __name__ == "__main__":
    main()
