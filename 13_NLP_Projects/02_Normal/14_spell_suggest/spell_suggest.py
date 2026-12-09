"""Normal 14 - Spelling Suggestions

Generate edit-one candidates and rank them by dictionary membership.

Run:
    python spell_suggest.py
"""
import string

VOCABULARY = {
    "language", "languages", "learning", "machine", "natural", "processing",
    "project", "projects", "python", "text", "model", "models", "token",
    "tokens", "data", "science", "search", "speech", "tagging", "writing",
}
ALPHABET = string.ascii_lowercase


def edits_one(word):
    splits = [(word[:i], word[i:]) for i in range(len(word) + 1)]
    deletes = [left + right[1:] for left, right in splits if right]
    transposes = [left + right[1] + right[0] + right[2:] for left, right in splits if len(right) > 1]
    replaces = [left + char + right[1:] for left, right in splits if right for char in ALPHABET]
    inserts = [left + char + right for left, right in splits for char in ALPHABET]
    return set(deletes + transposes + replaces + inserts)


def suggestions(word, vocabulary=VOCABULARY):
    return sorted(candidate for candidate in edits_one(word) if candidate in vocabulary)


def main():
    for word in ["langauge", "machin", "projct", "tokns"]:
        print(f"{word:<10} -> {suggestions(word)}")
    return suggestions("langauge")


if __name__ == "__main__":
    main()
