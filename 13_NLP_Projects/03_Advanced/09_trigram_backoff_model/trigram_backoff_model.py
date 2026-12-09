"""Advanced 09 - Trigram Model with Backoff

Score text with a trigram model that backs off to shorter contexts.

Run:
    python trigram_backoff_model.py
"""
import math
import re
from collections import Counter

CORPUS = [
    "the quick brown fox jumps over the lazy dog",
    "the quick brown cat sleeps near the lazy dog",
    "a quick brown fox runs through the green field",
    "the lazy dog sleeps in the warm sun",
]
TESTS = ["the quick brown fox", "the lazy dog sleeps", "a green field"]


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def train(corpus):
    unigrams = Counter()
    bigrams = Counter()
    trigrams = Counter()
    vocabulary = set()
    for sentence in corpus:
        tokens = ["<s>", "<s>"] + tokenize(sentence) + ["</s>"]
        vocabulary.update(tokens)
        unigrams.update(tokens)
        bigrams.update(zip(tokens, tokens[1:]))
        trigrams.update(zip(tokens, tokens[1:], tokens[2:]))
    return unigrams, bigrams, trigrams, vocabulary


def trigram_probability(a, b, c, counts):
    unigrams, bigrams, trigrams, vocabulary = counts
    size = len(vocabulary)
    if (a, b, c) in trigrams:
        return trigrams[(a, b, c)] / bigrams[(a, b)]
    if (b, c) in bigrams:
        return 0.5 * bigrams[(b, c)] / unigrams[b]
    return 0.2 * (unigrams[c] + 1) / (sum(unigrams.values()) + size)


def score(sentence, counts):
    unigrams, bigrams, trigrams, vocabulary = counts
    tokens = ["<s>", "<s>"] + tokenize(sentence) + ["</s>"]
    total = 0.0
    for first, second, third in zip(tokens, tokens[1:], tokens[2:]):
        total += math.log(max(trigram_probability(first, second, third, counts), 1e-12))
    positions = len(tokens) - 2
    return total, math.exp(-total / positions)


def main():
    counts = train(CORPUS)
    print("Unique trigrams:", len(counts[2]))
    print("Top trigrams:", counts[2].most_common(4))
    for sentence in TESTS:
        log_probability, perplexity = score(sentence, counts)
        print(f"{sentence:<28} logP={log_probability:7.2f} perplexity={perplexity:7.2f}")
    return counts


if __name__ == "__main__":
    main()
