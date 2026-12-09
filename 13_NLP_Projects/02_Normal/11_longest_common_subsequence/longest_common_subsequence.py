"""Normal 11 - Longest Common Subsequence

Find the longest sequence shared by two strings in order.

Run:
    python longest_common_subsequence.py
"""
A = "AGGTAB"
B = "GXTXAYB"


def lcs(first, second):
    rows, cols = len(first) + 1, len(second) + 1
    table = [[0] * cols for _ in range(rows)]
    for i in range(1, rows):
        for j in range(1, cols):
            if first[i - 1] == second[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])
    result = []
    i, j = len(first), len(second)
    while i and j:
        if first[i - 1] == second[j - 1]:
            result.append(first[i - 1])
            i -= 1
            j -= 1
        elif table[i - 1][j] >= table[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(result))


def main():
    common = lcs(A, B)
    print("A:", A)
    print("B:", B)
    print("LCS:", common, " length:", len(common))
    return common


if __name__ == "__main__":
    main()
