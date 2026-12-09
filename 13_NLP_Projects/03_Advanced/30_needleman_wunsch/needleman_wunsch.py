"""Advanced 30 - Needleman-Wunsch Alignment

Align two strings globally with dynamic programming.

Run:
    python needleman_wunsch.py
"""
MATCH, MISMATCH, GAP = 2, -1, -2
PAIRS = [("GATTACA", "GCATGCU"), ("language", "luggage")]


def align(first, second):
    rows, cols = len(first) + 1, len(second) + 1
    scores = [[0] * cols for _ in range(rows)]
    for i in range(1, rows):
        scores[i][0] = scores[i - 1][0] + GAP
    for j in range(1, cols):
        scores[0][j] = scores[0][j - 1] + GAP
    for i in range(1, rows):
        for j in range(1, cols):
            diagonal = scores[i - 1][j - 1] + (MATCH if first[i - 1] == second[j - 1] else MISMATCH)
            scores[i][j] = max(diagonal, scores[i - 1][j] + GAP, scores[i][j - 1] + GAP)
    top, bottom = [], []
    i, j = len(first), len(second)
    while i > 0 and j > 0:
        current = scores[i][j]
        if first[i - 1] == second[j - 1] and current == scores[i - 1][j - 1] + MATCH:
            top.append(first[i - 1])
            bottom.append(second[j - 1])
            i -= 1
            j -= 1
        elif current == scores[i - 1][j - 1] + MISMATCH:
            top.append(first[i - 1])
            bottom.append(second[j - 1])
            i -= 1
            j -= 1
        elif current == scores[i - 1][j] + GAP:
            top.append(first[i - 1])
            bottom.append("-")
            i -= 1
        else:
            top.append("-")
            bottom.append(second[j - 1])
            j -= 1
    while i > 0:
        top.append(first[i - 1])
        bottom.append("-")
        i -= 1
    while j > 0:
        top.append("-")
        bottom.append(second[j - 1])
        j -= 1
    return "".join(reversed(top)), "".join(reversed(bottom)), scores[-1][-1], scores


def main():
    for first, second in PAIRS:
        top, bottom, score, _ = align(first, second)
        print(f"First : {first}")
        print(f"Second: {second}")
        print(f"Aligned: {top}")
        print(f"         {bottom}")
        print("Score:", score)
        matches = sum(a == b and a != "-" for a, b in zip(top, bottom))
        print("Matches:", matches, " Columns:", len(top))
        print()
    return align(PAIRS[0][0], PAIRS[0][1])


if __name__ == "__main__":
    main()
