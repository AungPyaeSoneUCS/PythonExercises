"""Basic 07 - Word Frequency

Count how often each word appears, ignoring case.

Run:
    python word_frequency.py
"""
import re
from collections import Counter

TEXT = ("The cat sat on the mat. The dog sat on the log. The cat and the dog "
        "became friends, and the mat became their favourite place.")


def word_counts(text):
    words = re.findall(r"[a-z']+", text.lower())
    return Counter(words)


def main(text=None):
    counts = word_counts(text or TEXT)
    print("Vocabulary size:", len(counts))
    for word, count in counts.most_common():
        print(f"{word:<10} {count}")
    return counts


if __name__ == "__main__":
    main()
