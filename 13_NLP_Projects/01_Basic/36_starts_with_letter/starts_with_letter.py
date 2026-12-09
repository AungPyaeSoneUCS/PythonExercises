"""Basic 36 - Words Starting With a Letter

Filter a vocabulary to words that begin with a chosen letter.

Run:
    python starts_with_letter.py
"""
import re

TEXT = ("Python powers practical projects. Programmers practise patterns, "
        "while poets prefer playful prose and precise punctuation.")


def starting_with(text, letter):
    words = {word.lower() for word in re.findall(r"[A-Za-z]+", text)}
    return sorted(word for word in words if word.startswith(letter.lower()))


def main(text=None):
    matches = starting_with(text or TEXT, "p")
    print("Words starting with 'p':")
    print(", ".join(matches))
    print("Count:", len(matches))
    return matches


if __name__ == "__main__":
    main()
