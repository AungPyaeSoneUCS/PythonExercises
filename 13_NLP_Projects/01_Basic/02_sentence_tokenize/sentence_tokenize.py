"""Basic 02 - Sentence Tokenizer

Break a paragraph into sentences using punctuation boundaries.

Run:
    python sentence_tokenize.py
"""
import re

TEXT = ("NLP is fun. It powers search engines! Can we build a chatbot? "
        "Yes, we can. Dr. Smith works on NLP too.")


def split_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [part.strip() for part in parts if part.strip()]


def main(text=None):
    sentences = split_sentences(text or TEXT)
    for number, sentence in enumerate(sentences, 1):
        print(f"{number}. {sentence}")
    print("Sentence count:", len(sentences))
    return sentences


if __name__ == "__main__":
    main()
