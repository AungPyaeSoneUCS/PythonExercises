"""Normal 43 - Sentence Similarity

Compare two sentences with TF-IDF and cosine similarity.

Run:
    python sentence_similarity.py
"""
import re
import math
from collections import Counter

SENTENCE_A = "the cat sat on the warm mat"
SENTENCE_B = "a cat was resting on the soft mat"


def tfidf_pair(first, second):
    a = re.findall(r"[a-z]+", first.lower())
    b = re.findall(r"[a-z]+", second.lower())
    vocabulary = sorted(set(a) | set(b))
    counts_a, counts_b = Counter(a), Counter(b)
    vector_a, vector_b = [], []
    for term in vocabulary:
        idf = math.log(3 / (1 + ((term in counts_a) + (term in counts_b)))) + 1
        vector_a.append((counts_a[term] / len(a)) * idf)
        vector_b.append((counts_b[term] / len(b)) * idf)
    return vector_a, vector_b, vocabulary


def main():
    a, b, vocabulary = tfidf_pair(SENTENCE_A, SENTENCE_B)
    dot = sum(x * y for x, y in zip(a, b))
    norm = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    score = dot / norm if norm else 0.0
    print("Vocabulary:", vocabulary)
    print("Similarity:", round(score, 4))
    return score


if __name__ == "__main__":
    main()
