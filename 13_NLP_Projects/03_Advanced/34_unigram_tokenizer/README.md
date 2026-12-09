<div align="center">

# Unigram Tokenizer

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 34 of 50 · Advanced**

Segment words with the Viterbi algorithm over a unigram vocabulary.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../33_wordpiece_tokenizer/README.md) · [Next →](../35_tfidf_vectorizer_class/README.md)

</div>

---

## ✨ What it does

A unigram tokenizer assigns a probability to every subword and picks the segmentation with the highest total probability. Viterbi makes the search linear.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/34_unigram_tokenizer
python unigram_tokenizer.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
lowest   -> ['lowest']  logP=-2.813
newer    -> ['newer']  logP=-2.303
widest   -> ['widest']  logP=-3.219
low      -> ['low']  logP=-1.609
widen    -> ['wide', 'n']  logP=-5.627
Vocabulary size: 19
```

## 🔍 How it works

1. Assign probabilities to a small subword vocabulary.
2. Score every possible segmentation with log probabilities.
3. Backtrack to recover the best segmentation.

## 🧩 Key concepts

- **Unigram language model**
- **Viterbi**
- **Segmentation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../33_wordpiece_tokenizer/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../35_tfidf_vectorizer_class/README.md)

</div>
