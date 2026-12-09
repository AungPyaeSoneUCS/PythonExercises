"""Normal 30 - Lexicon Sentiment Scoring

Score sentiment with a small lexicon and negation handling.

Run:
    python senti_lexicon.py
"""
import re

TEXT = "The plot was not good but the acting was excellent and the ending was wonderful"
LEXICON = {
    "good": 1.0, "great": 1.5, "excellent": 2.0, "wonderful": 2.0,
    "amazing": 2.0, "fine": 0.5, "bad": -1.0, "awful": -2.0,
    "terrible": -2.0, "boring": -1.5, "poor": -1.0, "weak": -0.8,
}
NEGATORS = {"not", "never", "no", "hardly"}


def score(text):
    words = re.findall(r"[a-z']+", text.lower())
    total = 0.0
    negate = 0
    hits = []
    for word in words:
        if word in NEGATORS:
            negate = 3
            continue
        if word in LEXICON:
            value = LEXICON[word] * (-1 if negate > 0 else 1)
            total += value
            hits.append((word, value))
        if negate > 0:
            negate -= 1
    return total, hits


def main():
    total, hits = score(TEXT)
    print("Tokens scored:", hits)
    print("Total score:", round(total, 2))
    print("Label:", "positive" if total > 0 else "negative" if total < 0 else "neutral")
    return total


if __name__ == "__main__":
    main()
