"""Normal 48 - Soundex Phonetic Code

Encode surnames by how they sound rather than how they are spelt.

Run:
    python soundex.py
"""
NAMES = ["Robert", "Rupert", "Rubin", "Ashcraft", "Ashcroft", "Tymczak", "Honeyman"]
CODES = {
    "B": "1", "F": "1", "P": "1", "V": "1",
    "C": "2", "G": "2", "J": "2", "K": "2", "Q": "2", "S": "2", "X": "2", "Z": "2",
    "D": "3", "T": "3",
    "L": "4",
    "M": "5", "N": "5",
    "R": "6",
}


def soundex(name):
    letters = [char for char in name.upper() if char.isalpha()]
    if not letters:
        return "0000"
    first = letters[0]
    encoded = []
    previous = CODES.get(first, "")
    for char in letters[1:]:
        code = CODES.get(char, "")
        if code and code != previous:
            encoded.append(code)
        if char not in "HW":
            previous = code
    return (first + "".join(encoded) + "000")[:4]


def main():
    for name in NAMES:
        print(f"{name:<10} {soundex(name)}")
    return {name: soundex(name) for name in NAMES}


if __name__ == "__main__":
    main()
