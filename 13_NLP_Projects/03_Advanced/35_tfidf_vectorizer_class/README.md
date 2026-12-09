<div align="center">

# TF-IDF Vectorizer Class

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 35 of 50 · Advanced**

Build a reusable fit-transform vectorizer from scratch.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../34_unigram_tokenizer/README.md) · [Next →](../36_nlp_pipeline_class/README.md)

</div>

---

## ✨ What it does

This project packages TF-IDF into a small scikit-learn-style class with fit, transform and fit_transform methods.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/35_tfidf_vectorizer_class
python tfidf_vectorizer_class.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vocabulary: ['a', 'and', 'became', 'cat', 'dog', 'friends', 'in', 'likes', 'mat', 'on', 'park', 'played', 'sat', 'the', 'warm']
IDF: [1.916, 1.916, 1.916, 1.223, 1.511, 1.916, 1.916, 1.916, 1.511, 1.916, 1.916, 1.916, 1.916, 1.223, 1.916]
Document 1: top term='the' weight=0.408
  0.00 0.00 0.00 0.20 0.00 0.00 0.00 0.00 0.25 0.32 0.00 0.00 0.32 0.41 0.00
Document 2: top term='the' weight=0.408
  0.00 0.00 0.00 0.00 0.25 0.00 0.32 0.00 0.00 0.00 0.32 0.32 0.00 0.41 0.00
Document 3: top term='the' weight=0.349
  0.00 0.27 0.27 0.17 0.22 0.27 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.35 0.00
Document 4: top term='a' weight=0.639
  0.64 0.00 0.00 0.20 0.00 0.00 0.00 0.32 0.25 0.00 0.00 0.00 0.00 0.00 0.32
Transform new text: [0.639, 0.0, 0.0, 0.408, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.639]
```

## 🔍 How it works

1. Learn the vocabulary and document frequencies in fit.
2. Compute smoothed IDF values and transform documents.
3. Inspect the matrix and the top weighted term per document.

## 🧩 Key concepts

- **Vectorizers**
- **Fit and transform**
- **IDF smoothing**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../34_unigram_tokenizer/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../36_nlp_pipeline_class/README.md)

</div>
