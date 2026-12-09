"""Basic 17 - Reverse Sentence Order

Put the words of a sentence into reverse order.

Run:
    python reverse_sentence.py
"""
TEXT = "The quick brown fox jumps over the lazy dog"


def reverse_sentence(text):
    return " ".join(reversed(text.split()))


def main(text=None):
    text = text or TEXT
    swapped = reverse_sentence(text)
    print("Original:", text)
    print("Reversed:", swapped)
    print("Word count:", len(text.split()))
    return swapped


if __name__ == "__main__":
    main()
