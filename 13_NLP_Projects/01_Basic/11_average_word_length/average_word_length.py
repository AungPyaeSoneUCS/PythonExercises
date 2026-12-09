"""Basic 11 - Average Word Length

Compute the mean, shortest and longest word length.

Run:
    python average_word_length.py
"""
import re

TEXT = ("Short words move quickly. Extraordinary vocabulary demonstrates "
        "sophistication, but clarity usually wins the reader's attention.")


def length_stats(text):
    words = re.findall(r"[A-Za-z']+", text)
    lengths = [len(word) for word in words]
    return words, lengths


def main(text=None):
    words, lengths = length_stats(text or TEXT)
    average = sum(lengths) / len(lengths)
    print("Words:", len(words))
    print("Average length:", round(average, 2))
    print("Shortest:", min(lengths), " Longest:", max(lengths))
    print("Longest word:", max(words, key=len))
    return average


if __name__ == "__main__":
    main()
