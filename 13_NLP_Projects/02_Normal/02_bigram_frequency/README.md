<div align="center">

# Bigram Frequency

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 02 of 50 · Normal**

Count the most common two-word phrases in a corpus.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../01_ngrams/README.md) · [Next →](../03_trigram_frequency/README.md)

</div>

---

## ✨ What it does

Bigram counts reveal repeated phrases such as new york or machine learning and are a quick way to spot collocations.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/02_bigram_frequency
python bigram_frequency.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Unique bigrams: 21
machine learning       4
natural language       2
language processing     2
learning models         1
models learn          1
learn patterns       1
patterns machine        1
learning needs          1
needs data           1
data natural        1
```

## 🔍 How it works

1. Tokenize a multi-sentence corpus.
2. Pair each word with the next one.
3. Count the pairs and print the top ten.

## 🧩 Key concepts

- **Bigrams**
- **Counter**
- **Phrase frequency**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../01_ngrams/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../03_trigram_frequency/README.md)

</div>
