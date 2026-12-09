"""Basic 16 - Reverse Each Word

Flip the letters inside every word while keeping word order.

Run:
    python reverse_words.py
"""
TEXT = "Natural language processing is easier than it looks"


def reverse_words(text):
    return " ".join(word[::-1] for word in text.split())


def main(text=None):
    text = text or TEXT
    flipped = reverse_words(text)
    print("Original:", text)
    print("Reversed:", flipped)
    print("Round trip:", reverse_words(flipped) == text)
    return flipped


if __name__ == "__main__":
    main()
