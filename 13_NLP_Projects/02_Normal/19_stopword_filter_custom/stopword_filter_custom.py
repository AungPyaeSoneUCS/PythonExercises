"""Normal 19 - Custom Stopword Filtering

Protect negations while removing ordinary stopwords.

Run:
    python stopword_filter_custom.py
"""
import re

TEXT = "the movie was not good and the plot was never exciting but the cast was fine"
STOPWORDS = {"the", "was", "and", "but", "a", "an", "is", "are", "of", "to", "in"}
PROTECTED = {"not", "never", "no"}


def filter_words(text, stopwords=STOPWORDS, keep=PROTECTED):
    words = re.findall(r"[a-z']+", text.lower())
    return [word for word in words if word not in stopwords or word in keep]


def naive_filter(text):
    words = re.findall(r"[a-z']+", text.lower())
    return [word for word in words if word not in STOPWORDS]


def main():
    print("Naive :", naive_filter(TEXT))
    print("Custom:", filter_words(TEXT))
    return filter_words(TEXT)


if __name__ == "__main__":
    main()
