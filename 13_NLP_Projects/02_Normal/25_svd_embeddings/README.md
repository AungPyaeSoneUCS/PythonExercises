<div align="center">

# SVD Word Embeddings

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 25 of 50 · Normal**

Compress a PPMI matrix into two-dimensional word vectors.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../24_ppmi_matrix/README.md) · [Next →](../26_kmeans_cluster_words/README.md)

</div>

---

## ✨ What it does

Truncated SVD discovers the strongest latent dimensions of the co-occurrence matrix. The resulting dense vectors behave like simple word embeddings.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/25_svd_embeddings
python svd_embeddings.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## 🖥️ Example output

```text
drinks    x=-2.143 y= 1.214
water     x=-1.988 y=-1.563
dog       x=-1.904 y= 1.011
milk      x=-1.714 y=-1.510
cat       x=-1.700 y= 1.255
likes     x=-1.418 y= 1.097
eats      x=-1.308 y= 1.110
chases    x=-1.167 y=-0.912
meat      x=-1.154 y=-1.106
fish      x=-1.053 y=-1.124
mouse     x=-1.031 y= 0.340
cheese    x=-0.999 y=-0.799
Top singular values: [5.252 3.912 3.469]
```

## 🔍 How it works

1. Build a PPMI matrix.
2. Run numpy's singular value decomposition.
3. Project each word onto the first two components.

## 🧩 Key concepts

- **Singular value decomposition**
- **Dimensionality reduction**
- **Word vectors**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Try different dimensions or hyper-parameters and watch how the numbers change.

---

<div align="center">

[← Previous](../24_ppmi_matrix/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../26_kmeans_cluster_words/README.md)

</div>
