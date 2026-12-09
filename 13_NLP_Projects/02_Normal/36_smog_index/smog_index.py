"""Normal 36 - SMOG Readability Index

Estimate reading grade from polysyllabic words.

Run:
    python smog_index.py
"""
import re
import math

TEXT = ("Regular exercise improves cardiovascular health. "
        "Adults should aim for thirty minutes of moderate activity each day. "
        "Consult a doctor before beginning a new programme.")


def syllables(word):
    return max(1, len(re.findall(r"[aeiouy]+", word.lower())))


def main():
    words = re.findall(r"[A-Za-z]+", TEXT)
    sentences = [part for part in re.split(r"(?<=[.!?])\s+", TEXT.strip()) if part]
    polysyllables = [word for word in words if syllables(word) >= 3]
    smog = 1.043 * math.sqrt(30 * len(polysyllables) / len(sentences)) + 3.1291
    print("Words:", len(words), " Sentences:", len(sentences))
    print("Polysyllables:", len(polysyllables))
    print("SMOG grade:", round(smog, 1))
    return smog


if __name__ == "__main__":
    main()
