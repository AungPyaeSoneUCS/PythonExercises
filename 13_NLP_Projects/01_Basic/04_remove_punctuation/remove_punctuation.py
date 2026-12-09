"""Basic 04 - Remove Punctuation

Strip punctuation characters while keeping the words readable.

Run:
    python remove_punctuation.py
"""
import string

TEXT = "Hello, world! NLP isn't hard... it's fun; really?"


def remove_punctuation(text):
    return text.translate(str.maketrans("", "", string.punctuation))


def main(text=None):
    text = text or TEXT
    clean = remove_punctuation(text)
    print("Original :", text)
    print("Cleaned  :", clean)
    print("Removed  :", len(text) - len(clean), "characters")
    return clean


if __name__ == "__main__":
    main()
