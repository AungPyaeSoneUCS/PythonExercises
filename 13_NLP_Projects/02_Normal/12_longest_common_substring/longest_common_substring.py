"""Normal 12 - Longest Common Substring

Find the longest contiguous text shared by two strings.

Run:
    python longest_common_substring.py
"""
A = "natural language processing"
B = "language models process language"


def longest_common_substring(first, second):
    table = [[0] * (len(second) + 1) for _ in range(len(first) + 1)]
    best = 0
    end = 0
    for i in range(1, len(first) + 1):
        for j in range(1, len(second) + 1):
            if first[i - 1] == second[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
                if table[i][j] > best:
                    best = table[i][j]
                    end = i
    return first[end - best:end], best


def main():
    text, length = longest_common_substring(A, B)
    print("A:", A)
    print("B:", B)
    print("Longest common substring:", repr(text), " length:", length)
    return text


if __name__ == "__main__":
    main()
