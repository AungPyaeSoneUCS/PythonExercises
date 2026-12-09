"""Basic 24 - Collapse Repeated Spaces

Replace runs of spaces with a single clean space.

Run:
    python collapse_spaces.py
"""
import re

TEXT = "  This    sentence   has     too many      spaces.   "


def collapse(text):
    return re.sub(r"\s+", " ", text).strip()


def main(text=None):
    text = text or TEXT
    clean = collapse(text)
    print("Before:", repr(text))
    print("After :", repr(clean))
    print("Before length:", len(text), " After length:", len(clean))
    return clean


if __name__ == "__main__":
    main()
