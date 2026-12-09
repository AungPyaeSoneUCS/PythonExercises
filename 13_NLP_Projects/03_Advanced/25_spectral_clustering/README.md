<div align="center">

# Spectral Clustering

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 25 of 50 · Advanced**

Cluster words using the eigenvectors of a similarity graph.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../24_dbscan_words/README.md) · [Next →](../26_pagerank_word_graph/README.md)

</div>

---

## ✨ What it does

Spectral clustering uses the graph Laplacian to reveal groups even when they are not linearly separable. The first eigenvectors provide a new coordinate system for k-means.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/25_spectral_clustering
python spectral_clustering.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## 🖥️ Example output

```text
Cluster 0: ['bus', 'car', 'drives', 'fuel', 'garage', 'parks', 'road', 'station', 'stops', 'track', 'train', 'uses']
Cluster 1: ['chases', 'drinks', 'eats', 'fish', 'milk']
Cluster 2: ['cat', 'cheese', 'dog', 'meat', 'mouse', 'water']
Smallest eigenvalues: [0.     0.159  0.7433]
```

## 🔍 How it works

1. Build a Gaussian similarity matrix over word vectors.
2. Compute the normalised Laplacian and its smallest eigenvectors.
3. Run k-means on the eigenvector coordinates.

## 🧩 Key concepts

- **Spectral clustering**
- **Graph Laplacian**
- **Eigenvectors**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Try different dimensions or hyper-parameters and watch how the numbers change.

---

<div align="center">

[← Previous](../24_dbscan_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../26_pagerank_word_graph/README.md)

</div>
