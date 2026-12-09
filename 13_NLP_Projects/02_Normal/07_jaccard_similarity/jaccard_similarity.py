"""Normal 07 - Jaccard Similarity

Measure overlap between two word sets.

Run:
    python jaccard_similarity.py
"""
import re

SENTENCE_A = "the cat sat on the warm mat"
SENTENCE_B = "the cat slept on the soft mat"


def jaccard(first, second):
    a = set(re.findall(r"[a-z]+", first.lower()))
    b = set(re.findall(r"[a-z]+", second.lower()))
    return len(a & b) / len(a | b)


def main(text=None):
    print("A:", SENTENCE_A)
    print("B:", SENTENCE_B)
    score = jaccard(SENTENCE_A, SENTENCE_B)
    print("Jaccard similarity:", round(score, 4))
    print("Shared words:", sorted(set(SENTENCE_A.lower().split()) & set(SENTENCE_B.lower().split())))
    return score


if __name__ == "__main__":
    main()
