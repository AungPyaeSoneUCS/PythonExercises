<div align="center">

# Simplified Metaphone

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 49 of 50 · Normal**

Encode words with a compact set of phonetic rewrite rules.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../48_soundex/README.md) · [Next →](../50_text_normalize_pipeline/README.md)

</div>

---

## ✨ What it does

Metaphone improves on Soundex by handling digraphs and silent letters. This simplified version covers the most common English patterns.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/49_metaphone_simple
python metaphone_simple.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
phone        FN
fone         FN
knight       NT
night        NT
science      SKNK
psychology   SKLK
though       0
tough        T
```

## 🔍 How it works

1. Uppercase the word and replace common digraphs.
2. Drop vowels after the first character and map consonants.
3. Collapse repeated codes and print the key.

## 🧩 Key concepts

- **Metaphone**
- **Digraphs**
- **Phonetic keys**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../48_soundex/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../50_text_normalize_pipeline/README.md)

</div>
