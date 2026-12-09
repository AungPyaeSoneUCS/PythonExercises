"""Basic 22 - Convert to kebab-case

Produce a URL-friendly kebab-case slug.

Run:
    python kebab_case.py
"""
import re

TEXT = "Build a Natural Language Processing Pipeline!"


def to_kebab(text):
    words = re.findall(r"[A-Za-z0-9]+", text.lower())
    return "-".join(words)


def main(text=None):
    text = text or TEXT
    print("Input:", text)
    print("kebab:", to_kebab(text))
    return to_kebab(text)


if __name__ == "__main__":
    main()
