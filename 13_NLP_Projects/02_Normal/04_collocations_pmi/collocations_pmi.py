"""Normal 04 - Rank Collocations with PMI

Use pointwise mutual information to find strong word pairs.

Run:
    python collocations_pmi.py
"""
import re
import math
from collections import Counter

TEXT = ("machine learning models learn from data. machine learning improves with data. "
        "deep learning is a kind of machine learning. data science uses machine learning. "
        "natural language processing uses deep learning and machine learning.")


def pmi_table(text):
    words = re.findall(r"[a-z]+", text.lower())
    unigrams = Counter(words)
    pairs = Counter(zip(words, words[1:]))
    total = len(words)
    results = []
    for (left, right), count in pairs.items():
        if count < 2:
            continue
        p_pair = count / total
        p_left = unigrams[left] / total
        p_right = unigrams[right] / total
        score = math.log2(p_pair / (p_left * p_right))
        results.append((score, left, right, count))
    return sorted(results, reverse=True)


def main(text=None):
    for score, left, right, count in pmi_table(text or TEXT)[:10]:
        print(f"{left} {right:<14} count={count}  PMI={score:.2f}")
    return pmi_table(text or TEXT)


if __name__ == "__main__":
    main()
