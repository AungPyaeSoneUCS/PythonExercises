"""Basic 41 - Replace a Whole Word

Replace a word without touching longer words that contain it.

Run:
    python replace_word.py
"""
import re

TEXT = ("This project is fun. The fun factor matters, but functioning software "
        "matters more. Fun projects teach real skills.")


def replace_word(text, old, new):
    pattern = re.compile(rf"\b{re.escape(old)}\b", re.IGNORECASE)
    return pattern.sub(new, text)


def main(text=None):
    text = text or TEXT
    replaced = replace_word(text, "fun", "exciting")
    print("Before:", text)
    print("After :", replaced)
    return replaced


if __name__ == "__main__":
    main()
