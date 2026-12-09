"""Basic 03 - Lowercase and Normalise

Collapse whitespace and lowercase text into a canonical form.

Run:
    python lowercase_normalize.py
"""
import re

TEXT = "  Natural   Language Processing\tis   FUN!  "


def normalize(text):
    return re.sub(r"\s+", " ", text).strip().lower()


def main(text=None):
    raw = text or TEXT
    clean = normalize(raw)
    print("Raw  :", repr(raw))
    print("Clean:", repr(clean))
    print("Characters before:", len(raw), " after:", len(clean))
    return clean


if __name__ == "__main__":
    main()
