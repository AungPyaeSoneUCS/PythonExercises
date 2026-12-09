"""Basic 08 - Top N Words

Rank a document's words and show the top five.

Run:
    python top_words.py
"""
import re
from collections import Counter

TEXT = ("Data science uses data to answer questions. Good data science needs "
        "clean data, careful questions and clear communication. Data skills matter.")


def top_words(text, n=5, min_length=3):
    words = re.findall(r"[a-z]+", text.lower())
    counts = Counter(word for word in words if len(word) >= min_length)
    return counts.most_common(n)


def main(text=None):
    ranked = top_words(text or TEXT)
    print("Top words:")
    for rank, (word, count) in enumerate(ranked, 1):
        print(f"{rank}. {word:<12} {count}")
    return ranked


if __name__ == "__main__":
    main()
