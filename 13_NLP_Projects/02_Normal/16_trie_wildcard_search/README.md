<div align="center">

# Trie Wildcard Search

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 16 of 50 · Normal**

Search a prefix tree where dots match any single character.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../15_autocomplete_trie/README.md) · [Next →](../17_stem_words/README.md)

</div>

---

## ✨ What it does

Wildcard search turns the trie into a tiny pattern matcher. A recursive walk follows every child when it sees a dot.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/16_trie_wildcard_search
python trie_wildcard_search.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
c.t   -> ['cat', 'cut']
do.   -> ['dog', 'dot']
c..e  -> ['cute']
z..   -> []
```

## 🔍 How it works

1. Insert the vocabulary into a trie.
2. Walk the pattern one character at a time.
3. At a dot, branch into every child and merge the results.

## 🧩 Key concepts

- **Tries**
- **Recursion**
- **Wildcard patterns**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../15_autocomplete_trie/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../17_stem_words/README.md)

</div>
