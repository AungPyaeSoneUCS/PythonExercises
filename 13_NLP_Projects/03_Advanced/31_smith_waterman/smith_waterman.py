"""Advanced 31 - Smith-Waterman Local Alignment

Find the best matching local region between two strings.

Run:
    python smith_waterman.py
"""
MATCH, MISMATCH, GAP = 2, -1, -2
PAIRS = [("GGTTGACTA", "TGTTACGG"), ("natural language", "the language model")]


def local_align(first, second):
    rows, cols = len(first) + 1, len(second) + 1
    scores = [[0] * cols for _ in range(rows)]
    best = (0, 0, 0)
    for i in range(1, rows):
        for j in range(1, cols):
            diagonal = scores[i - 1][j - 1] + (MATCH if first[i - 1] == second[j - 1] else MISMATCH)
            value = max(0, diagonal, scores[i - 1][j] + GAP, scores[i][j - 1] + GAP)
            scores[i][j] = value
            if value > best[0]:
                best = (value, i, j)
    score, i, j = best
    top, bottom = [], []
    while i > 0 and j > 0 and scores[i][j] > 0:
        if first[i - 1] == second[j - 1] and scores[i][j] == scores[i - 1][j - 1] + MATCH:
            top.append(first[i - 1])
            bottom.append(second[j - 1])
            i -= 1
            j -= 1
        elif scores[i][j] == scores[i - 1][j - 1] + MISMATCH:
            top.append(first[i - 1])
            bottom.append(second[j - 1])
            i -= 1
            j -= 1
        elif scores[i][j] == scores[i - 1][j] + GAP:
            top.append(first[i - 1])
            bottom.append("-")
            i -= 1
        else:
            top.append("-")
            bottom.append(second[j - 1])
            j -= 1
    return "".join(reversed(top)), "".join(reversed(bottom)), score, scores


def main():
    for first, second in PAIRS:
        top, bottom, score, _ = local_align(first, second)
        print(f"First : {first}")
        print(f"Second: {second}")
        print(f"Local match: {top}")
        print(f"             {bottom}")
        print("Best local score:", score)
        print()
    return local_align(PAIRS[0][0], PAIRS[0][1])


if __name__ == "__main__":
    main()
