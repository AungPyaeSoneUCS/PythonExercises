"""Normal 03 - Trigram Frequency

Find repeated three-word sequences in text.

Run:
    python trigram_frequency.py
"""
import re
from collections import Counter

TEXT = ("the quick brown fox jumps over the lazy dog. the quick brown cat "
        "sleeps near the lazy dog. the quick brown fox runs away.")


def trigrams(text):
    words = re.findall(r"[a-z]+", text.lower())
    return Counter(zip(words, words[1:], words[2:]))


def main(text=None):
    counts = trigrams(text or TEXT)
    print("Unique trigrams:", len(counts))
    for gram, count in counts.most_common(8):
        print(f"{' '.join(gram):<32} {count}")
    return counts


if __name__ == "__main__":
    main()
