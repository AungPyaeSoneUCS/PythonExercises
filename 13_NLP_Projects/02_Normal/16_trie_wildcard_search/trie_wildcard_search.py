"""Normal 16 - Trie Wildcard Search

Search a prefix tree where dots match any single character.

Run:
    python trie_wildcard_search.py
"""
WORDS = ["cat", "car", "cart", "dog", "dot", "dove", "cut", "cute", "bat"]


class Node:
    def __init__(self):
        self.children = {}
        self.end = False


def insert(root, word):
    node = root
    for char in word:
        node = node.children.setdefault(char, Node())
    node.end = True


def search(node, pattern, prefix, results):
    if not pattern:
        if node.end:
            results.append(prefix)
        return
    head, rest = pattern[0], pattern[1:]
    if head == ".":
        for char, child in node.children.items():
            search(child, rest, prefix + char, results)
    elif head in node.children:
        search(node.children[head], rest, prefix + head, results)


def main():
    root = Node()
    for word in WORDS:
        insert(root, word)
    for pattern in ["c.t", "do.", "c..e", "z.."]:
        results = []
        search(root, pattern, "", results)
        print(f"{pattern:<5} -> {sorted(results)}")
    return "cart"


if __name__ == "__main__":
    main()
