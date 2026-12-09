<div align="center">

# Bigram Language Model

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 08 of 50 · Advanced**

Train a smoothed bigram model and score sentences.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../07_sentiment_classifier/README.md) · [Next →](../09_trigram_backoff_model/README.md)

</div>

---

## ✨ What it does

A bigram language model predicts each word from the previous one. Add-k smoothing prevents unseen pairs from receiving zero probability.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/08_bigram_language_model
python bigram_language_model.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vocabulary size: 13
Most common bigrams: [(('<s>', 'the'), 4), (('the', 'cat'), 3), (('sat', 'on'), 3), (('the', 'dog'), 3), (('cat', 'sat'), 2)]
the cat sat on the mat           logP=  -6.08 perplexity=  2.39
the dog slept on the log         logP= -12.01 perplexity=  5.56
a cat played                     logP=  -7.55 perplexity=  6.61
Generated: the dog played and the dog and the
```

## 🔍 How it works

1. Count unigrams and bigrams in the training corpus.
2. Estimate smoothed conditional probabilities.
3. Score sentences and compute perplexity.

## 🧩 Key concepts

- **Language models**
- **Add-k smoothing**
- **Perplexity**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../07_sentiment_classifier/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../09_trigram_backoff_model/README.md)

</div>
