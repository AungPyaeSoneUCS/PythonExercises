"""Basic 39 - Words With a Suffix

Find words that end with a chosen suffix.

Run:
    python words_with_suffix.py
"""
import re

TEXT = ("Learning, coding and testing are daily activities. Organisation and "
        "communication bring satisfaction, while careful planning brings calm.")


def with_suffix(text, suffix):
    words = sorted({word.lower() for word in re.findall(r"[A-Za-z]+", text)})
    return [word for word in words if word.endswith(suffix.lower())]


def main(text=None):
    suffix = "ing"
    matches = with_suffix(text or TEXT, suffix)
    print(f"Words ending with {suffix!r}:")
    for word in matches:
        print(" -", word)
    print("Count:", len(matches))
    return matches


if __name__ == "__main__":
    main()
