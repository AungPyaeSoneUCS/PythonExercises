<div align="center">

# Flesch Reading Ease

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 33 of 50 · Normal**

Score how easy a passage is to read.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../32_intensify_words/README.md) · [Next →](../34_flesch_kincaid_grade/README.md)

</div>

---

## ✨ What it does

The Flesch reading-ease formula balances sentence length and syllables per word. Higher scores mean easier text.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/33_readability_flesch
python readability_flesch.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Words: 27
Sentences: 3
Flesch reading ease: 47.3
Band: difficult
```

## 🔍 How it works

1. Count sentences, words and syllables.
2. Apply 206.835 - 1.015 * words/sentences - 84.6 * syllables/words.
3. Map the score to a plain-language difficulty band.

## 🧩 Key concepts

- **Readability**
- **Syllables**
- **Formula evaluation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../32_intensify_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../34_flesch_kincaid_grade/README.md)

</div>
