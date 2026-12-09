<div align="center">

# Trigram Model with Backoff

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 09 of 50 · Advanced**

Score text with a trigram model that backs off to shorter contexts.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../08_bigram_language_model/README.md) · [Next →](../10_markov_text_generator/README.md)

</div>

---

## ✨ What it does

Higher-order n-grams are more specific but sparser. Backoff uses a trigram when possible and falls back to a bigram or unigram otherwise.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/09_trigram_backoff_model
python trigram_backoff_model.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Unique trigrams: 31
Top trigrams: [(('<s>', '<s>', 'the'), 3), (('the', 'lazy', 'dog'), 3), (('<s>', 'the', 'quick'), 2), (('the', 'quick', 'brown'), 2)]
the quick brown fox          logP=  -5.32 perplexity=   2.90
the lazy dog sleeps          logP=  -6.70 perplexity=   3.82
a green field                logP=  -7.22 perplexity=   6.07
```

## 🔍 How it works

1. Count trigrams, bigrams and unigrams.
2. For each position, try the trigram, then the bigram, then the unigram.
3. Score sentences and compare the model with a plain unigram baseline.

## 🧩 Key concepts

- **Trigrams**
- **Backoff**
- **Sparse counts**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../08_bigram_language_model/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../10_markov_text_generator/README.md)

</div>
