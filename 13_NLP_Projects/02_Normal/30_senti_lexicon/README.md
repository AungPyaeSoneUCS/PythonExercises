<div align="center">

# Lexicon Sentiment Scoring

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 30 of 50 · Normal**

Score sentiment with a small lexicon and negation handling.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../29_keyword_extraction_tfidf/README.md) · [Next →](../31_negations/README.md)

</div>

---

## ✨ What it does

A sentiment lexicon assigns positive and negative weights to words. Negation flips the sign of the next few tokens.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/30_senti_lexicon
python senti_lexicon.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Tokens scored: [('good', -1.0), ('excellent', 2.0), ('wonderful', 2.0)]
Total score: 3.0
Label: positive
```

## 🔍 How it works

1. Tokenize the sentence and track negation.
2. Add lexicon weights, flipping them inside a negation window.
3. Convert the total score into a label.

## 🧩 Key concepts

- **Sentiment lexicons**
- **Negation scope**
- **Polarity**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../29_keyword_extraction_tfidf/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../31_negations/README.md)

</div>
