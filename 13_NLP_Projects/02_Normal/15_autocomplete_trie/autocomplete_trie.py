"""Normal 15 - Autocomplete with a Trie

Store a vocabulary in a prefix tree and list completions.

Run:
    python autocomplete_trie.py
"""
WORDS = ["language", "languid", "lantern", "machine", "learning", "natural",
         "processing", "python", "project", "program", "progress"]


class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.end = True

    def completions(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]
        results = []
        self._collect(node, prefix, results)
        return sorted(results)

    def _collect(self, node, prefix, results):
        if node.end:
            results.append(prefix)
        for char, child in sorted(node.children.items()):
            self._collect(child, prefix + char, results)


def main():
    trie = Trie()
    for word in WORDS:
        trie.insert(word)
    for prefix in ["lan", "pro", "ma", "zz"]:
        print(f"{prefix!r}: {trie.completions(prefix)}")
    return trie.completions("pro")


if __name__ == "__main__":
    main()
