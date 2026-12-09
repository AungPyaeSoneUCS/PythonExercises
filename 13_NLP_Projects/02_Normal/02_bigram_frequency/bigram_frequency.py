"""Normal 02 - Bigram Frequency

Count the most common two-word phrases in a corpus.

Run:
    python bigram_frequency.py
"""
import re
from collections import Counter

TEXT = ("machine learning models learn patterns. machine learning needs data. "
        "natural language processing uses machine learning. data science and "
        "machine learning work together. natural language processing is fun.")


def bigrams(text):
    words = re.findall(r"[a-z]+", text.lower())
    return Counter(zip(words, words[1:]))


def main(text=None):
    counts = bigrams(text or TEXT)
    print("Unique bigrams:", len(counts))
    for (first, second), count in counts.most_common(10):
        print(f"{first} {second:<14} {count}")
    return counts


if __name__ == "__main__":
    main()
