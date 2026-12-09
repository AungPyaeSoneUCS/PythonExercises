"""Normal 41 - Extract and Normalise Dates

Convert several date formats into ISO YYYY-MM-DD.

Run:
    python regex_ner_dates.py
"""
import re
from datetime import datetime

TEXT = ("Kickoff is on 2026-04-12. The review is 05/06/2026, and the launch "
        "is July 18, 2026. A retro happened on 2025-12-01.")

PATTERNS = [
    (re.compile(r"\b\d{4}-\d{2}-\d{2}\b"), ["%Y-%m-%d"]),
    (re.compile(r"\b\d{2}/\d{2}/\d{4}\b"), ["%d/%m/%Y", "%m/%d/%Y"]),
    (re.compile(r"\b(?:January|February|March|April|May|June|July|August|September|"
                r"October|November|December)\s+\d{1,2},\s+\d{4}\b"), ["%B %d, %Y"]),
]


def normalise(text):
    found = []
    for pattern, formats in PATTERNS:
        for match in pattern.findall(text):
            for fmt in formats:
                try:
                    found.append((match, datetime.strptime(match, fmt).date().isoformat()))
                    break
                except ValueError:
                    continue
    return found


def main():
    for original, iso in normalise(TEXT):
        print(f"{original:<20} -> {iso}")
    return normalise(TEXT)


if __name__ == "__main__":
    main()
