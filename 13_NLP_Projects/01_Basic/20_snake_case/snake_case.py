"""Basic 20 - Convert to snake_case

Turn prose or camelCase into lower snake_case.

Run:
    python snake_case.py
"""
import re

TEXT = "Natural Language Processing Projects"


def to_snake(text):
    spaced = re.sub(r"[^A-Za-z0-9]+", " ", text).strip()
    spaced = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", spaced)
    return "_".join(part.lower() for part in spaced.split())


def main(text=None):
    text = text or TEXT
    print("Input:", text)
    print("snake:", to_snake(text))
    return to_snake(text)


if __name__ == "__main__":
    main()
