"""Normal 50 - Full Text Normalisation Pipeline

Chain cleaning, tokenisation, stopword removal and stemming.

Run:
    python text_normalize_pipeline.py
"""
import re

TEXT = "The QUICK brown foxes were JUMPING over the lazy dogs, and they kept running!"
STOPWORDS = {"the", "were", "over", "and", "they", "a", "an", "is", "are", "was", "be"}


def stem(word):
    for suffix in ("ingly", "edly", "ing", "ies", "es", "ed", "ly", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            word = word[:-len(suffix)]
            break
    if len(word) > 2 and word[-1] == word[-2] and word[-1] not in "aeiou":
        word = word[:-1]
    return word


def pipeline(text):
    lowered = text.lower()
    cleaned = re.sub(r"[^a-z\s]", " ", lowered)
    tokens = re.findall(r"[a-z]+", cleaned)
    content = [token for token in tokens if token not in STOPWORDS]
    stems = [stem(token) for token in content]
    return lowered, cleaned, tokens, content, stems


def main():
    lowered, cleaned, tokens, content, stems = pipeline(TEXT)
    print("1. Lower   :", lowered)
    print("2. Clean   :", cleaned)
    print("3. Tokens  :", tokens)
    print("4. Content :", content)
    print("5. Stems   :", stems)
    return stems


if __name__ == "__main__":
    main()
