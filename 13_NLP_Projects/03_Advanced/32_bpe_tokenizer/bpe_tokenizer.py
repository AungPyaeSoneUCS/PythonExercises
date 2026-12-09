"""Advanced 32 - Byte Pair Encoding Tokenizer

Learn subword merges from a corpus and tokenise with them.

Run:
    python bpe_tokenizer.py
"""
from collections import Counter

CORPUS = {
    "low": 5, "lower": 2, "lowest": 1, "newest": 2, "newer": 3,
    "wider": 2, "widest": 1, "lowly": 1, "new": 4, "wide": 3,
}
MERGES = 12
END = "</w>"


def word_tokens(word):
    return list(word) + [END]


def pair_counts(vocabulary):
    counts = Counter()
    for tokens, frequency in vocabulary:
        for first, second in zip(tokens, tokens[1:]):
            counts[(first, second)] += frequency
    return counts


def merge(vocabulary, pair):
    merged = pair[0] + pair[1]
    updated = []
    for tokens, frequency in vocabulary:
        result = []
        index = 0
        while index < len(tokens):
            if index < len(tokens) - 1 and (tokens[index], tokens[index + 1]) == pair:
                result.append(merged)
                index += 2
            else:
                result.append(tokens[index])
                index += 1
        updated.append((result, frequency))
    return updated


def apply(tokens, merges):
    result = tokens
    for pair in merges:
        merged = pair[0] + pair[1]
        output = []
        index = 0
        while index < len(result):
            if index < len(result) - 1 and (result[index], result[index + 1]) == pair:
                output.append(merged)
                index += 2
            else:
                output.append(result[index])
                index += 1
        result = output
    return result


def main():
    vocabulary = [(word_tokens(word), frequency) for word, frequency in CORPUS.items()]
    learned = []
    for step in range(MERGES):
        counts = pair_counts(vocabulary)
        if not counts:
            break
        pair, frequency = counts.most_common(1)[0]
        vocabulary = merge(vocabulary, pair)
        learned.append((pair, frequency))
        print(f"merge {step + 1:2d}: {pair[0]!r} + {pair[1]!r} -> {pair[0] + pair[1]!r} (freq {frequency})")
    for word in ["lowest", "newer", "widest", "low"]:
        print(f"{word:<8} -> {apply(word_tokens(word), [pair for pair, _ in learned])}")
    return learned


if __name__ == "__main__":
    main()
