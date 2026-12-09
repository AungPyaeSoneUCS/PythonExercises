"""Basic 38 - Words With a Prefix

Search a text for words that share a given prefix.

Run:
    python words_with_prefix.py
"""
import re

TEXT = ("Processing text requires preparation. Preprocessing removes noise, "
        "and a good process produces predictable, professional results.")


def with_prefix(text, prefix):
    words = sorted({word.lower() for word in re.findall(r"[A-Za-z]+", text)})
    return [word for word in words if word.startswith(prefix.lower())]


def main(text=None):
    prefix = "pre"
    matches = with_prefix(text or TEXT, prefix)
    print(f"Words with prefix {prefix!r}:")
    for word in matches:
        print(" -", word)
    print("Count:", len(matches))
    return matches


if __name__ == "__main__":
    main()
