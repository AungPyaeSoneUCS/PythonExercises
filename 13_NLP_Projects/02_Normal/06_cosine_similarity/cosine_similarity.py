"""Normal 06 - Cosine Similarity

Compare two documents by the angle between their term vectors.

Run:
    python cosine_similarity.py
"""
import re
import math
from collections import Counter

DOC_A = "natural language processing is fun and useful"
DOC_B = "natural language processing helps computers understand text"


def vector(text, vocabulary):
    counts = Counter(re.findall(r"[a-z]+", text.lower()))
    return [counts.get(term, 0) for term in vocabulary]


def cosine(first, second):
    dot = sum(a * b for a, b in zip(first, second))
    norm_a = math.sqrt(sum(a * a for a in first))
    norm_b = math.sqrt(sum(b * b for b in second))
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0


def main(text=None):
    vocabulary = sorted(set(re.findall(r"[a-z]+", (DOC_A + " " + DOC_B).lower())))
    a, b = vector(DOC_A, vocabulary), vector(DOC_B, vocabulary)
    print("Shared vocabulary:", len(vocabulary))
    print("Vector A:", a)
    print("Vector B:", b)
    print("Cosine similarity:", round(cosine(a, b), 4))
    return cosine(a, b)


if __name__ == "__main__":
    main()
