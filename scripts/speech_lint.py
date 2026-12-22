#!/usr/bin/env python3
"""Check a speech (English) for timing, long sentences and stock phrasing.

Usage: python speech_lint.py speech.txt --seconds 90 [--wpm 125]
Lines starting with # or > are ignored. It flags habits, it does not detect AI.
"""
import argparse
import re
import statistics
import sys

STOCK = [
    r"in today'?s (?:\w+ )?world", r"\bdelve\b", r"\btapestry\b", r"\btestament to\b",
    r"\bpivotal\b", r"\bmultifaceted\b", r"\bbeacon of\b", r"\bfoster(?:s|ing)?\b",
    r"\bmoreover\b", r"\bfurthermore\b", r"\bin conclusion\b", r"\bit is important to note\b",
    r"\bnot (?:just|only|merely)\b[^.?!]{0,80}\bbut\b", r"\bnow more than ever\b",
    r"\bunderscor(?:e|es|ed|ing)\b", r"\bparamount\b", r"\bholistic\b",
    r"\bparadigm\b", r"\bat this critical juncture\b",
]


def clean(text):
    lines = [l for l in text.splitlines() if not l.lstrip().startswith(("#", ">"))]
    return "\n".join(lines).replace("\u2019", "'")


def analyse(text, seconds=None, wpm=125):
    body = clean(text)
    words = [w for w in body.split() if any(c.isalnum() for c in w)]
    sentences = [s for s in re.split(r"(?:(?<=[.?!])|(?<=[.?!][\x22\u201d]))\s+|\n\s*\n", body) if s.split()]
    lengths = [len(s.split()) for s in sentences]
    warnings = []
    duration = len(words) / wpm * 60
    if seconds and duration > seconds:
        warnings.append(f"over time: about {duration:.0f}s for a {seconds}s slot")
    for pattern in STOCK:
        for match in re.finditer(pattern, body, re.IGNORECASE):
            warnings.append(f"stock phrase: {match.group(0)!r}")
    for sentence, n in zip(sentences, lengths):
        if n > 30:
            warnings.append(f"long sentence ({n} words): {sentence[:50]}...")
    if len(lengths) >= 5 and statistics.pstdev(lengths) < 3:
        warnings.append("flat rhythm: sentences are nearly the same length")
    return {"words": len(words), "seconds": round(duration), "warnings": warnings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--seconds", type=int)
    parser.add_argument("--wpm", type=int, default=125)
    args = parser.parse_args()
    with open(args.file, encoding="utf-8") as handle:
        report = analyse(handle.read(), args.seconds, args.wpm)
    print(f"{report['words']} words, about {report['seconds']}s at {args.wpm} wpm")
    for warning in report["warnings"]:
        print("-", warning)
    sys.exit(1 if report["warnings"] else 0)


if __name__ == "__main__":
    main()
