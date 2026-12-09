"""Basic 18 - Capitalise Sentences

Uppercase the first letter after every sentence boundary.

Run:
    python capitalize_sentences.py
"""
import re

TEXT = "nlp is fun. it powers search engines! can we build a chatbot? yes, we can."


def capitalize_sentences(text):
    return re.sub(r"(^|[.!?]\s+)([a-z])",
                  lambda match: match.group(1) + match.group(2).upper(),
                  text)


def main(text=None):
    text = text or TEXT
    fixed = capitalize_sentences(text)
    print("Before:", text)
    print("After :", fixed)
    return fixed


if __name__ == "__main__":
    main()
