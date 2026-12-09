"""Basic 48 - Convert to Leetspeak

Swap letters for digits to create a playful leetspeak style.

Run:
    python leetspeak.py
"""
TEXT = "Elite hackers love leetspeak"
TABLE = str.maketrans({
    "a": "4", "e": "3", "i": "1", "o": "0", "s": "5", "t": "7",
    "A": "4", "E": "3", "I": "1", "O": "0", "S": "5", "T": "7",
})


def leet(text):
    return text.translate(TABLE)


def main(text=None):
    text = text or TEXT
    print("Plain:", text)
    print("Leet :", leet(text))
    print("Characters changed:", sum(1 for a, b in zip(text, leet(text)) if a != b))
    return leet(text)


if __name__ == "__main__":
    main()
