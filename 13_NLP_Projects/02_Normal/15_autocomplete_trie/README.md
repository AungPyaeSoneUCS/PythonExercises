<div align="center">

# Autocomplete with a Trie

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 15 of 50 · Normal**

Store a vocabulary in a prefix tree and list completions.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../14_spell_suggest/README.md) · [Next →](../16_trie_wildcard_search/README.md)

</div>

---

## ✨ What it does

A trie makes prefix lookup proportional to the prefix length rather than the vocabulary size. It is the data structure behind many autocomplete boxes.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/15_autocomplete_trie
python autocomplete_trie.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
'lan': ['language', 'languid', 'lantern']
'pro': ['processing', 'program', 'progress', 'project']
'ma': ['machine']
'zz': []
```

## 🔍 How it works

1. Insert each vocabulary word character by character.
2. Walk the trie following the query prefix.
3. Collect every word below the final node.

## 🧩 Key concepts

- **Tries**
- **Prefix trees**
- **Autocomplete**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../14_spell_suggest/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../16_trie_wildcard_search/README.md)

</div>
