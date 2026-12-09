"""Basic 37 - Words Ending With a Letter

Find vocabulary items that end with a target letter.

Run:
    python ends_with_letter.py
"""
import re

TEXT = ("Reading and writing are rewarding. Learning brings understanding, "
        "and practising coding keeps the mind growing and glowing.")


def ending_with(text, letter):
    words = {word.lower() for word in re.findall(r"[A-Za-z]+", text)}
    return sorted(word for word in words if word.endswith(letter.lower()))


def main(text=None):
    matches = ending_with(text or TEXT, "g")
    print("Words ending with 'g':")
    print(", ".join(matches))
    print("Count:", len(matches))
    return matches


if __name__ == "__main__":
    main()
