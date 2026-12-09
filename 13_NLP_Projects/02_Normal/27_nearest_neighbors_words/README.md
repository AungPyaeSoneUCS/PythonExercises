<div align="center">

# Nearest Neighbour Words

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 27 of 50 · Normal**

Find words with the most similar co-occurrence profiles.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../26_kmeans_cluster_words/README.md) · [Next →](../28_textrank_sentences/README.md)

</div>

---

## ✨ What it does

Cosine similarity between co-occurrence rows finds words used in similar contexts. This is the distributional hypothesis in action.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/27_nearest_neighbors_words
python nearest_neighbors_words.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
drinks    0.356
eats      0.336
mouse     0.280
dog       0.272
likes     0.260
```

## 🔍 How it works

1. Build a PPMI matrix for a small vocabulary.
2. Take the row for a query word.
3. Rank every other word by cosine similarity.

## 🧩 Key concepts

- **Cosine similarity**
- **Distributional hypothesis**
- **Nearest neighbours**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../26_kmeans_cluster_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../28_textrank_sentences/README.md)

</div>
