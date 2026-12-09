"""Normal 08 - Dice Coefficient

Compare text using overlapping character bigrams.

Run:
    python dice_coefficient.py
"""
WORD_A = "night"
WORD_B = "nacht"


def bigrams(text):
    return {text[index:index + 2] for index in range(len(text) - 1)}


def dice(first, second):
    a, b = bigrams(first), bigrams(second)
    return 2 * len(a & b) / (len(a) + len(b))


def main(text=None):
    score = dice(WORD_A, WORD_B)
    print("A:", WORD_A, "bigrams:", sorted(bigrams(WORD_A)))
    print("B:", WORD_B, "bigrams:", sorted(bigrams(WORD_B)))
    print("Dice coefficient:", round(score, 4))
    return score


if __name__ == "__main__":
    main()
