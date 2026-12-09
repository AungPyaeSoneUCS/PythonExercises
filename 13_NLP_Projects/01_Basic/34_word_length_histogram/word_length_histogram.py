"""Basic 34 - Word Length Histogram

Show the distribution of word lengths as a text bar chart.

Run:
    python word_length_histogram.py
"""
import re
from collections import Counter

TEXT = ("The sun rises over the quiet town. Birds sing, shops open, and "
        "people begin their busy days with coffee and conversation.")


def length_histogram(text):
    lengths = [len(word) for word in re.findall(r"[A-Za-z]+", text)]
    return Counter(lengths)


def main(text=None):
    counts = length_histogram(text or TEXT)
    print("Word length histogram")
    for length in sorted(counts):
        print(f"{length:2d} | {'#' * counts[length]} ({counts[length]})")
    return counts


if __name__ == "__main__":
    main()
