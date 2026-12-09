"""Normal 34 - Flesch-Kincaid Grade Level

Estimate the US school grade needed to read a passage.

Run:
    python flesch_kincaid_grade.py
"""
import re

TEXT = ("Machine learning models learn patterns from examples. "
        "A model trained on clear data usually performs better. "
        "Evaluation helps us understand whether the model is reliable.")


def syllables(word):
    groups = re.findall(r"[aeiouy]+", word.lower())
    return max(1, len(groups))


def main():
    words = re.findall(r"[A-Za-z]+", TEXT)
    sentences = [part for part in re.split(r"(?<=[.!?])\s+", TEXT.strip()) if part]
    total_syllables = sum(syllables(word) for word in words)
    grade = 0.39 * (len(words) / len(sentences)) + 11.8 * (total_syllables / len(words)) - 15.59
    print("Words:", len(words), " Sentences:", len(sentences), " Syllables:", total_syllables)
    print("Flesch-Kincaid grade:", round(grade, 1))
    return grade


if __name__ == "__main__":
    main()
