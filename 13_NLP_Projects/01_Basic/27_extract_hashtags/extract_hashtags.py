"""Basic 27 - Extract Hashtags

Collect hashtags from a social media style post.

Run:
    python extract_hashtags.py
"""
import re
from collections import Counter

TEXT = ("Loving the new #NLP toolkit! #MachineLearning and #nlp make "
        "text analysis fun. Try #Python for your next #project.")

PATTERN = re.compile(r"#(\w+)")


def extract_hashtags(text):
    return Counter(tag.lower() for tag in PATTERN.findall(text))


def main(text=None):
    tags = extract_hashtags(text or TEXT)
    print("Hashtags:", dict(tags))
    print("Unique:", len(tags), " Total:", sum(tags.values()))
    return tags


if __name__ == "__main__":
    main()
