"""Basic 50 - Text Statistics Summary

Report characters, words, sentences, vocabulary and averages.

Run:
    python text_stats_summary.py
"""
import re

TEXT = ("Natural language processing combines ideas from linguistics and computer "
        "science. It helps search engines, assistants and translators understand "
        "people. Small projects make the ideas easier to learn.")


def stats(text):
    words = re.findall(r"[A-Za-z']+", text)
    sentences = [part for part in re.split(r"(?<=[.!?])\s+", text.strip()) if part]
    unique = {word.lower() for word in words}
    return {
        "characters": len(text),
        "letters": sum(1 for char in text if char.isalpha()),
        "words": len(words),
        "unique_words": len(unique),
        "sentences": len(sentences),
        "avg_word_length": sum(len(word) for word in words) / max(1, len(words)),
    }


def main(text=None):
    report = stats(text or TEXT)
    print("Text statistics")
    for key, value in report.items():
        if isinstance(value, float):
            print(f"  {key:<15} {value:.2f}")
        else:
            print(f"  {key:<15} {value}")
    return report


if __name__ == "__main__":
    main()
