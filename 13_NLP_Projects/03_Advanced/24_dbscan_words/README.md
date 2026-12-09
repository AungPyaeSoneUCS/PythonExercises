<div align="center">

# DBSCAN Word Clustering

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 24 of 50 · Advanced**

Cluster word vectors by density and label outliers as noise.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../23_agglomerative_clustering/README.md) · [Next →](../25_spectral_clustering/README.md)

</div>

---

## ✨ What it does

DBSCAN groups points that are close together and marks isolated points as noise. It does not need the number of clusters in advance.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/24_dbscan_words
python dbscan_words.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## 🖥️ Example output

```text
cluster 0: ['bus', 'car', 'drives', 'fuel', 'garage', 'parks', 'road', 'station', 'stops', 'track', 'train', 'uses']
cluster 1: ['cat', 'chases', 'cheese', 'dog', 'drinks', 'eats', 'fish', 'meat', 'milk', 'mouse', 'water']
Clusters: 2  Noise points: 0
```

## 🔍 How it works

1. Build two-dimensional vectors with SVD.
2. Find core points with enough neighbours inside eps.
3. Expand clusters from core points and label the rest as noise.

## 🧩 Key concepts

- **DBSCAN**
- **Density**
- **Outlier detection**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Try different dimensions or hyper-parameters and watch how the numbers change.

---

<div align="center">

[← Previous](../23_agglomerative_clustering/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../25_spectral_clustering/README.md)

</div>
