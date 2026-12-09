"""Normal 35 - Gunning Fog Index

Estimate readability from long words and sentence length.

Run:
    python gunning_fog.py
"""
import re

TEXT = ("The implementation demonstrates considerable sophistication. "
        "Engineers evaluate performance systematically. "
        "Simple writing communicates ideas clearly to a wider audience.")


def syllables(word):
    return max(1, len(re.findall(r"[aeiouy]+", word.lower())))


def main():
    words = re.findall(r"[A-Za-z]+", TEXT)
    sentences = [part for part in re.split(r"(?<=[.!?])\s+", TEXT.strip()) if part]
    complex_words = [word for word in words if syllables(word) >= 3]
    fog = 0.4 * ((len(words) / len(sentences)) + 100 * (len(complex_words) / len(words)))
    print("Words:", len(words), " Sentences:", len(sentences))
    print("Complex words:", len(complex_words), complex_words)
    print("Gunning fog index:", round(fog, 1))
    return fog


if __name__ == "__main__":
    main()
