<div align="center">

# Agglomerative Word Clustering

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 23 of 50 · Advanced**

Merge the closest word clusters with average linkage.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../22_plsa_topic_model/README.md) · [Next →](../24_dbscan_words/README.md)

</div>

---

## ✨ What it does

Agglomerative clustering starts with every item in its own cluster and repeatedly merges the closest pair. Average linkage scores a merge by the mean distance between members.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/23_agglomerative_clustering
python agglomerative_clustering.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Final clusters:
   ['station', 'stops']
   ['cat', 'chases', 'cheese', 'dog', 'drinks', 'eats', 'fish', 'meat', 'milk', 'mouse', 'water']
   ['bus', 'car', 'drives', 'fuel', 'garage', 'parks', 'road', 'track', 'train', 'uses']
Last merges:
  0.667  ['bus', 'car', 'drives', 'road']
  0.709  ['cat', 'chases', 'cheese', 'dog', 'drinks', 'eats', 'fish', 'meat', 'milk', 'mouse', 'water']
  0.711  ['bus', 'car', 'drives', 'road', 'uses']
  0.777  ['bus', 'car', 'drives', 'garage', 'parks', 'road', 'uses']
  0.816  ['bus', 'car', 'drives', 'fuel', 'garage', 'parks', 'road', 'track', 'train', 'uses']
```

## 🔍 How it works

1. Build word vectors from a co-occurrence matrix.
2. Compute average-link distance between every cluster pair.
3. Merge the closest pair until three clusters remain.

## 🧩 Key concepts

- **Hierarchical clustering**
- **Average linkage**
- **Dendrograms**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../22_plsa_topic_model/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../24_dbscan_words/README.md)

</div>
