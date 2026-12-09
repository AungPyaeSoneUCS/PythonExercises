"""Advanced 29 - Noisy Channel Spell Corrector

Rank spelling candidates by language and error probability.

Run:
    python noisy_channel_speller.py
"""
import math
import re
import string
from collections import Counter

CORPUS = (
    "natural language processing project python text model language learning "
    "machine learning project pipeline token language data science search "
    "language model learns patterns from text and language projects help"
)
TYPOS = ["langauge", "projct", "machin", "tokn", "pipelne"]
ALPHABET = string.ascii_lowercase


def words(text):
    return re.findall(r"[a-z]+", text.lower())


def train(text):
    counts = Counter(words(text))
    total = sum(counts.values())
    return {word: count / total for word, count in counts.items()}


def edits_one(word):
    splits = [(word[:i], word[i:]) for i in range(len(word) + 1)]
    deletes = [left + right[1:] for left, right in splits if right]
    transposes = [left + right[1] + right[0] + right[2:] for left, right in splits if len(right) > 1]
    replaces = [left + char + right[1:] for left, right in splits if right for char in ALPHABET]
    inserts = [left + char + right for left, right in splits for char in ALPHABET]
    return set(deletes + transposes + replaces + inserts)


def channel_score(original, candidate):
    return -abs(len(original) - len(candidate)) - sum(a != b for a, b in zip(original, candidate))


def correct(word, priors, limit=4):
    candidates = {candidate for candidate in edits_one(word) if candidate in priors}
    if not candidates:
        candidates = {word}
    scored = [(math.log(priors.get(candidate, 1e-9)) + channel_score(word, candidate), candidate)
              for candidate in candidates]
    return sorted(scored, reverse=True)[:limit]


def main():
    priors = train(CORPUS)
    print("Vocabulary size:", len(priors))
    for typo in TYPOS:
        ranked = correct(typo, priors)
        detail = ", ".join(f"{candidate}({score:.2f})" for score, candidate in ranked)
        print(f"{typo:<10} -> {detail}")
    return priors


if __name__ == "__main__":
    main()
