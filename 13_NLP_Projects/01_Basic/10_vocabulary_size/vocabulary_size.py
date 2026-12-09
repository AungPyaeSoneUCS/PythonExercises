"""Basic 10 - Vocabulary Size and Diversity

Measure vocabulary size and the type-token ratio.

Run:
    python vocabulary_size.py
"""
import re

TEXT = ("The river runs through the valley. The valley is green, and the river "
        "is cold. Birds sing above the water while fish swim below the surface.")


def vocabulary_stats(text):
    tokens = re.findall(r"[a-z']+", text.lower())
    types = set(tokens)
    return len(tokens), len(types), len(types) / max(1, len(tokens))


def main(text=None):
    tokens, types, ratio = vocabulary_stats(text or TEXT)
    print("Tokens:", tokens)
    print("Types (unique words):", types)
    print("Type-token ratio:", round(ratio, 3))
    print("Interpretation:", "diverse" if ratio > 0.5 else "repetitive")
    return {"tokens": tokens, "types": types, "ratio": ratio}


if __name__ == "__main__":
    main()
