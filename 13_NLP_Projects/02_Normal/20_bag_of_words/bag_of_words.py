"""Normal 20 - Bag of Words

Represent a document as term counts in a fixed vocabulary.

Run:
    python bag_of_words.py
"""
import re
from collections import Counter

TEXT = "the cat and the dog played while the cat slept and the dog barked"


def bag_of_words(text):
    words = re.findall(r"[a-z]+", text.lower())
    vocabulary = sorted(set(words))
    counts = Counter(words)
    return vocabulary, [counts[term] for term in vocabulary]


def main():
    vocabulary, vector = bag_of_words(TEXT)
    print("Vocabulary:", vocabulary)
    print("Vector    :", vector)
    print("Length    :", len(vector))
    return dict(zip(vocabulary, vector))


if __name__ == "__main__":
    main()
