<div align="center">

# Lowercase and Normalise

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 03 of 50 · Basic**

Collapse whitespace and lowercase text into a canonical form.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../02_sentence_tokenize/README.md) · [Next →](../04_remove_punctuation/README.md)

</div>

---

## ✨ What it does

Case and spacing are noise for many tasks. Normalising early makes keyword search, counting and matching far more predictable.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/03_lowercase_normalize
python lowercase_normalize.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Raw  : '  Natural   Language Processing\tis   FUN!  '
Clean: 'natural language processing is fun!'
Characters before: 43  after: 35
```

## 🔍 How it works

1. Replace every run of whitespace with a single space.
2. Strip leading and trailing spaces.
3. Lowercase the whole string.

## 🧩 Key concepts

- **Whitespace normalisation**
- **str.lower**
- **Canonical text**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../02_sentence_tokenize/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../04_remove_punctuation/README.md)

</div>
