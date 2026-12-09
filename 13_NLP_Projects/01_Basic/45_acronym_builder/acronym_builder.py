"""Basic 45 - Build an Acronym

Create an acronym from the important words in a phrase.

Run:
    python acronym_builder.py
"""
import re

TEXT = "Natural Language Processing with Python"
STOPWORDS = {"a", "an", "and", "for", "in", "of", "on", "the", "to", "with"}


def acronym(text):
    words = re.findall(r"[A-Za-z0-9]+", text)
    letters = [word[0].upper() for word in words
               if word.lower() not in STOPWORDS and len(word) > 1]
    return "".join(letters)


def main(text=None):
    text = text or TEXT
    print("Phrase :", text)
    print("Acronym:", acronym(text))
    return acronym(text)


if __name__ == "__main__":
    main()
