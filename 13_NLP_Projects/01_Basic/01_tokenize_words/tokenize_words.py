"""Basic 01 - Tokenize Words

Split a paragraph into clean word tokens with a regular expression.

Run:
    python tokenize_words.py
"""
import re

TEXT = "Natural language processing turns messy text into useful structure. It is fun to build small NLP tools!"


def tokenize(text):
    return re.findall(r"[A-Za-z']+", text)


def main(text=None):
    text = text or TEXT
    words = tokenize(text)
    print("Text:", text)
    print("Tokens:", words)
    print("Token count:", len(words))
    print("Unique tokens:", len(set(word.lower() for word in words)))
    return words


if __name__ == "__main__":
    main()
