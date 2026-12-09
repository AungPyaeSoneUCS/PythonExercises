<div align="center">

# Cluster Words with k-Means

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 26 of 50 · Normal**

Group word vectors into k clusters with a tiny numpy k-means.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../25_svd_embeddings/README.md) · [Next →](../27_nearest_neighbors_words/README.md)

</div>

---

## ✨ What it does

Clustering embeddings groups words that appear in similar contexts. This project uses SVD vectors and a hand-written k-means loop.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/26_kmeans_cluster_words
python kmeans_cluster_words.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## 🖥️ Example output

```text
Cluster 0: ['chases', 'cheese', 'fish', 'meat', 'milk', 'mouse']
Cluster 1: ['cat', 'dog', 'drinks', 'eats', 'likes', 'water']
Cluster 2: ['bus', 'car', 'drives', 'fuel', 'garage', 'parks', 'road', 'station', 'stops', 'track', 'train', 'uses']
Centres:
  [ 0.    -2.008]
  [ 0.    -2.821]
  [-2.967  0.   ]
```

## 🔍 How it works

1. Build PPMI vectors and reduce them with SVD.
2. Initialise k centroids from the vectors.
3. Assign words and update centroids until stable.

## 🧩 Key concepts

- **k-means**
- **Clustering**
- **Embeddings**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Try different dimensions or hyper-parameters and watch how the numbers change.

---

<div align="center">

[← Previous](../25_svd_embeddings/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../27_nearest_neighbors_words/README.md)

</div>
