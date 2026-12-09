<div align="center">

# Spelling Suggestions

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 14 of 50 · Normal**

Generate edit-one candidates and rank them by dictionary membership.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../13_fuzzy_match/README.md) · [Next →](../15_autocomplete_trie/README.md)

</div>

---

## ✨ What it does

A classic spelling corrector creates all strings one edit away and keeps those found in a vocabulary. This project uses a compact hand-written dictionary.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/14_spell_suggest
python spell_suggest.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
langauge   -> ['language']
machin     -> ['machine']
projct     -> ['project']
tokns      -> ['tokens']
```

## 🔍 How it works

1. Generate deletes, inserts, replacements and transpositions.
2. Keep candidates that appear in the vocabulary.
3. Print the suggestions for a misspelled word.

## 🧩 Key concepts

- **Edit operations**
- **Candidate generation**
- **Spelling correction**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../13_fuzzy_match/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../15_autocomplete_trie/README.md)

</div>
