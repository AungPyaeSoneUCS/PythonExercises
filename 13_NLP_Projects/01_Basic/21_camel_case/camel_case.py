"""Basic 21 - Convert to camelCase

Build a lower camelCase identifier from a phrase.

Run:
    python camel_case.py
"""
import re

TEXT = "natural language processing helper"


def to_camel(text):
    words = re.findall(r"[A-Za-z0-9]+", text)
    if not words:
        return ""
    return words[0].lower() + "".join(word.capitalize() for word in words[1:])


def main(text=None):
    text = text or TEXT
    print("Input:", text)
    print("camel:", to_camel(text))
    return to_camel(text)


if __name__ == "__main__":
    main()
