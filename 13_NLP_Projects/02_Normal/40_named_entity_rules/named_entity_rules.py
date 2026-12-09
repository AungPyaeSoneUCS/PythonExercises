"""Normal 40 - Named Entity Rules

Spot names and places from capitalisation patterns.

Run:
    python named_entity_rules.py
"""
import re

TEXT = ("Ada Lovelace visited London in 1833. Charles Babbage showed her the "
        "Difference Engine. Later, Ada wrote notes about the Analytical Engine. "
        "The city of Paris honored her work.")


def entities(text):
    tokens = re.findall(r"[A-Za-z]+", text)
    candidates = []
    current = []
    for index, token in enumerate(tokens):
        if token[0].isupper():
            current.append(token)
        else:
            if current:
                candidates.append(current)
                current = []
    if current:
        candidates.append(current)
    results = []
    for group in candidates:
        if len(group) == 1 and group[0] in {"Ada", "Charles", "Later", "The"}:
            continue
        results.append(" ".join(group))
    return results


def main():
    found = entities(TEXT)
    for name in found:
        print("ENTITY:", name)
    print("Count:", len(found))
    return found


if __name__ == "__main__":
    main()
