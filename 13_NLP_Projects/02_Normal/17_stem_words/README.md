<div align="center">

# Stem Words with Suffix Rules

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 17 of 50 · Normal**

Reduce related words to a shared stem with simple rules.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../16_trie_wildcard_search/README.md) · [Next →](../18_lemmatize_rules/README.md)

</div>

---

## ✨ What it does

Stemming strips suffixes so that learning, learned and learns collapse towards one form. The result need not be a real word.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/17_stem_words
python stem_words.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
learning     -> learn
learned      -> learn
learns       -> learn
processing   -> proces
processed    -> proces
processes    -> proces
language     -> language
languages    -> languag
happiness    -> happi
happily      -> happi
running      -> run
boxes        -> box
```

## 🔍 How it works

1. Lowercase the word.
2. Check the longest matching suffix first.
3. Remove it, repair doubled consonants and return the stem.

## 🧩 Key concepts

- **Stemming**
- **Suffix stripping**
- **Morphology**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../16_trie_wildcard_search/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../18_lemmatize_rules/README.md)

</div>
