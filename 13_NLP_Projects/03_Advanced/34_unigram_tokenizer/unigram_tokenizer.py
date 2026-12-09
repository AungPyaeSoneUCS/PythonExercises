"""Advanced 34 - Unigram Tokenizer

Segment words with the Viterbi algorithm over a unigram vocabulary.

Run:
    python unigram_tokenizer.py
"""
import math

VOCABULARY = {
    "low": 0.20, "lower": 0.12, "lowest": 0.06, "new": 0.15, "newer": 0.10,
    "newest": 0.05, "wide": 0.12, "wider": 0.08, "widest": 0.04,
    "l": 0.02, "o": 0.03, "w": 0.03, "e": 0.03, "r": 0.03, "s": 0.03,
    "t": 0.03, "n": 0.03, "i": 0.02, "d": 0.02,
}
WORDS = ["lowest", "newer", "widest", "low", "widen"]


def segment(word, vocabulary=VOCABULARY):
    unknown = math.log(1e-9)
    best = [(-math.inf, None)] * (len(word) + 1)
    best[0] = (0.0, None)
    for end in range(1, len(word) + 1):
        for start in range(end):
            piece = word[start:end]
            score = math.log(vocabulary.get(piece, 1e-9))
            candidate = best[start][0] + score
            if best[start][0] > -math.inf and candidate > best[end][0]:
                best[end] = (candidate, start)
    pieces = []
    position = len(word)
    while position:
        start = best[position][1]
        pieces.append(word[start:position])
        position = start
    return list(reversed(pieces)), best[-1][0]


def main():
    for word in WORDS:
        pieces, score = segment(word)
        print(f"{word:<8} -> {pieces}  logP={score:.3f}")
    print("Vocabulary size:", len(VOCABULARY))
    return segment


if __name__ == "__main__":
    main()
