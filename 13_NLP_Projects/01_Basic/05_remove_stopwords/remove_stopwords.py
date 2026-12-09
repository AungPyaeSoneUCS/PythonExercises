"""Basic 05 - Remove Stopwords

Filter out common words that carry little topical meaning.

Run:
    python remove_stopwords.py
"""
import re

TEXT = ("The quick brown fox jumps over the lazy dog, and the dog sleeps. "
        "A fox is a wild animal that lives in the forest.")

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "for", "from",
    "has", "have", "he", "her", "his", "i", "in", "is", "it", "its", "of",
    "on", "or", "our", "she", "that", "the", "their", "them", "they", "this",
    "to", "was", "we", "were", "with", "you", "over", "into", "than",
}


def content_words(text):
    tokens = re.findall(r"[a-z']+", text.lower())
    return [token for token in tokens if token not in STOPWORDS]


def main(text=None):
    words = content_words(text or TEXT)
    print("Content words:", words)
    print("Kept:", len(words))
    print("Most common:", __import__("collections").Counter(words).most_common(5))
    return words


if __name__ == "__main__":
    main()
