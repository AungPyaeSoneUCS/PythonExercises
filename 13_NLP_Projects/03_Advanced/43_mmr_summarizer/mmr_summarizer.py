"""Advanced 43 - MMR Extractive Summarizer

Select summary sentences with maximal marginal relevance.

Run:
    python mmr_summarizer.py
"""
import math
import re
from collections import Counter

TEXT = (
    "Natural language processing helps computers understand human language. "
    "Search engines use language models to rank documents. "
    "Language models learn patterns from large text collections. "
    "Chatbots use language understanding to answer user questions. "
    "Machine translation converts text between languages. "
    "Evaluation is essential for building reliable NLP systems. "
    "Good evaluation measures accuracy, fluency and usefulness. "
    "Clean data makes every language model more reliable."
)
QUERY = "language models and evaluation"
SUMMARY_SIZE = 3
LAMBDA = 0.7


def sentences(text):
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text.strip()) if part.strip()]


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def tfidf(parts):
    tokenized = [tokenize(part) for part in parts]
    document_frequency = Counter()
    for tokens in tokenized:
        document_frequency.update(set(tokens))
    total = len(parts)
    vectors = []
    for tokens in tokenized:
        counts = Counter(tokens)
        vector = {term: (count / len(tokens)) * (math.log((1 + total) / (1 + document_frequency[term])) + 1)
                  for term, count in counts.items()}
        vectors.append(vector)
    return vectors


def cosine(a, b):
    keys = set(a) | set(b)
    dot = sum(a.get(key, 0) * b.get(key, 0) for key in keys)
    norm_a = math.sqrt(sum(value * value for value in a.values()))
    norm_b = math.sqrt(sum(value * value for value in b.values()))
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0


def main():
    parts = sentences(TEXT)
    vectors = tfidf(parts + [QUERY])
    query_vector = vectors[-1]
    candidates = vectors[:-1]
    selected = []
    remaining = list(range(len(parts)))
    while remaining and len(selected) < SUMMARY_SIZE:
        best_index, best_score = None, float("-inf")
        for index in remaining:
            relevance = cosine(candidates[index], query_vector)
            redundancy = max((cosine(candidates[index], candidates[chosen]) for chosen in selected), default=0.0)
            score = LAMBDA * relevance - (1 - LAMBDA) * redundancy
            if score > best_score:
                best_index, best_score = index, score
        selected.append(best_index)
        remaining.remove(best_index)
        print(f"Selected {best_index}: {parts[best_index]}  score={best_score:.3f}")
    print("\nSummary:")
    for index in selected:
        print(" -", parts[index])
    return selected


if __name__ == "__main__":
    main()
