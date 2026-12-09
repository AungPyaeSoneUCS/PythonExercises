"""Normal 21 - Binary Bag of Words

Mark which vocabulary terms appear instead of how often.

Run:
    python binary_bag_of_words.py
"""
import re

TEXT = "natural language processing uses language data and language models"


def binary_vector(text):
    words = re.findall(r"[a-z]+", text.lower())
    vocabulary = sorted(set(words))
    present = set(words)
    return vocabulary, [1 if term in present else 0 for term in vocabulary]


def main():
    vocabulary, vector = binary_vector(TEXT)
    print("Vocabulary:", vocabulary)
    print("Binary    :", vector)
    print("Active terms:", sum(vector), "of", len(vector))
    return vector


if __name__ == "__main__":
    main()
