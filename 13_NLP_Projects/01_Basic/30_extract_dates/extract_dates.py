"""Basic 30 - Extract Dates

Recognise several common date formats in text.

Run:
    python extract_dates.py
"""
import re

TEXT = ("The workshop starts on 2026-03-14 and ends on 15/03/2026. "
        "Registration closes on March 10, 2026. An older session ran on 2025-11-02.")

PATTERN = re.compile(
    r"\b\d{4}-\d{2}-\d{2}\b"
    r"|\b\d{2}/\d{2}/\d{4}\b"
    r"|\b(?:January|February|March|April|May|June|July|August|September|"
    r"October|November|December)\s+\d{1,2},\s+\d{4}\b"
)


def extract_dates(text):
    return PATTERN.findall(text)


def main(text=None):
    dates = extract_dates(text or TEXT)
    for date in dates:
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
            style = "ISO"
        elif re.fullmatch(r"\d{2}/\d{2}/\d{4}", date):
            style = "day/month/year"
        else:
            style = "named month"
        print(f"{date:<22} {style}")
    print("Count:", len(dates))
    return dates


if __name__ == "__main__":
    main()
