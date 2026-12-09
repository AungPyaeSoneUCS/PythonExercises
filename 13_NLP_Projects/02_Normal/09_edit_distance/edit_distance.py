"""Normal 09 - Levenshtein Edit Distance

Compute the minimum insertions, deletions and substitutions.

Run:
    python edit_distance.py
"""
PAIRS = [("kitten", "sitting"), ("flaw", "lawn"), ("language", "languages")]


def edit_distance(first, second):
    previous = list(range(len(second) + 1))
    for i, char_a in enumerate(first, 1):
        current = [i]
        for j, char_b in enumerate(second, 1):
            cost = 0 if char_a == char_b else 1
            current.append(min(previous[j] + 1,
                               current[j - 1] + 1,
                               previous[j - 1] + cost))
        previous = current
    return previous[-1]


def main():
    for a, b in PAIRS:
        print(f"{a:<10} -> {b:<10} distance={edit_distance(a, b)}")
    return [edit_distance(a, b) for a, b in PAIRS]


if __name__ == "__main__":
    main()
