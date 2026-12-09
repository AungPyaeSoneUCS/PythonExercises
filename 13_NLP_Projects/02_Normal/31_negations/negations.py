"""Normal 31 - Handle Negations

Show how negation flips the polarity of nearby words.

Run:
    python negations.py
"""
import re

SENTENCES = [
    "the service was good",
    "the service was not good",
    "the food was great but the room was not clean",
]
POSITIVE = {"good", "great", "excellent", "clean", "friendly"}
NEGATIVE = {"bad", "awful", "dirty", "rude", "slow"}
NEGATORS = {"not", "never", "no"}


def score(text, handle_negation=False):
    words = re.findall(r"[a-z]+", text.lower())
    total = 0
    negate = 0
    for word in words:
        if word in NEGATORS and handle_negation:
            negate = 2
            continue
        value = 1 if word in POSITIVE else -1 if word in NEGATIVE else 0
        if negate > 0 and value:
            value = -value
            negate -= 1
        total += value
    return total


def main():
    for sentence in SENTENCES:
        plain = score(sentence)
        smart = score(sentence, handle_negation=True)
        print(f"{sentence:<50} plain={plain:+d} smart={smart:+d}")
    return [score(sentence, True) for sentence in SENTENCES]


if __name__ == "__main__":
    main()
