<div align="center">

# Words With a Prefix

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 38 of 50 · Basic**

Search a text for words that share a given prefix.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../37_ends_with_letter/README.md) · [Next →](../39_words_with_suffix/README.md)

</div>

---

## ✨ What it does

Prefix search is the core of autocomplete. This simple version scans the vocabulary and keeps every word that starts with the query.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/38_words_with_prefix
python words_with_prefix.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Words with prefix 'pre':
 - predictable
 - preparation
 - preprocessing
Count: 3
```

## 🔍 How it works

1. Tokenize the text into lowercase words.
2. Keep words that start with the prefix.
3. Report the matches and how many were found.

## 🧩 Key concepts

- **Prefix search**
- **Autocomplete basics**
- **Filtering**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../37_ends_with_letter/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../39_words_with_suffix/README.md)

</div>
