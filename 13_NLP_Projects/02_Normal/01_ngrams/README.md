<div align="center">

# Generate N-Grams

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 01 of 50 · Normal**

Turn a token list into unigrams, bigrams and trigrams.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Start of level](../README.md) · [Next →](../02_bigram_frequency/README.md)

</div>

---

## ✨ What it does

N-grams are contiguous sequences of n tokens. They capture local context and are the foundation of language models and phrase detection.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/01_ngrams
python ngrams.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Tokens: 8

1-grams (8):
   natural
   language
   processing
   makes
   text
   easier
   to
   analyse

2-grams (7):
   natural language
   language processing
   processing makes
   makes text
   text easier
   easier to
   to analyse

3-grams (6):
   natural language processing
   language processing makes
   processing makes text
   makes text easier
   text easier to
   easier to analyse
```

## 🔍 How it works

1. Tokenize and lowercase the sample text.
2. Slide a window of size n across the token list.
3. Print unigrams, bigrams and trigrams separately.

## 🧩 Key concepts

- **N-grams**
- **Sliding windows**
- **zip**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Start of level](../README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../02_bigram_frequency/README.md)

</div>
