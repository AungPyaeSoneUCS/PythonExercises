"""Basic 28 - Extract Mentions

Find @mentions in a message and list them uniquely.

Run:
    python extract_mentions.py
"""
import re

TEXT = ("Thanks @Ada and @grace for the review. @Ada will present "
        "the NLP demo, and @linus will take notes. Ping @team_nlp too.")

PATTERN = re.compile(r"@(\w+)")


def extract_mentions(text):
    return sorted({name.lower() for name in PATTERN.findall(text)})


def main(text=None):
    mentions = extract_mentions(text or TEXT)
    print("Mentions:", [f"@{name}" for name in mentions])
    print("Count:", len(mentions))
    return mentions


if __name__ == "__main__":
    main()
