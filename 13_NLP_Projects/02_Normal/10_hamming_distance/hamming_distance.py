"""Normal 10 - Hamming Distance

Count positions where two equal-length strings differ.

Run:
    python hamming_distance.py
"""
PAIRS = [("karolin", "kathrin"), ("1011101", "1001001"), ("abc", "abc")]


def hamming(first, second):
    if len(first) != len(second):
        raise ValueError("Hamming distance needs equal-length strings")
    return sum(a != b for a, b in zip(first, second))


def main():
    for a, b in PAIRS:
        print(f"{a:<10} vs {b:<10} distance={hamming(a, b)}")
    return [hamming(a, b) for a, b in PAIRS]


if __name__ == "__main__":
    main()
