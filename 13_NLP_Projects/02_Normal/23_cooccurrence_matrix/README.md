<div align="center">

# Co-occurrence Matrix

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 23 of 50 · Normal**

Count how often words appear near each other in a corpus.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../22_one_hot_encoding/README.md) · [Next →](../24_ppmi_matrix/README.md)

</div>

---

## ✨ What it does

A co-occurrence matrix records context. Words used in similar contexts end up with similar rows, which is the intuition behind distributional semantics.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/23_cooccurrence_matrix
python cooccurrence_matrix.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vocabulary: ['cat', 'chases', 'cheese', 'dog', 'drinks', 'eats', 'fish', 'likes', 'meat', 'milk', 'mouse', 'water']
cat        0  2  0  1  1  1  1  0  0  1  1  0
chases     2  0  0  1  0  0  0  0  0  0  1  0
cheese     0  0  0  0  0  1  0  1  0  0  2  0
dog        1  1  0  0  1  1  0  0  1  0  0  1
drinks     1  0  0  1  0  0  0  0  0  1  0  1
eats       1  0  1  1  0  0  1  0  1  0  1  0
fish       1  0  0  0  0  1  0  0  0  0  0  0
likes      0  0  1  0  0  0  0  0  0  0  1  0
meat       0  0  0  1  0  1  0  0  0  0  0  0
milk       1  0  0  0  1  0  0  0  0  0  0  0
mouse      1  1  2  0  0  1  0  1  0  0  0  0
water      0  0  0  1  1  0  0  0  0  0  0  0
```

## 🔍 How it works

1. Choose a small vocabulary and a context window.
2. Scan the corpus and count neighbours on both sides.
3. Print the matrix as a table.

## 🧩 Key concepts

- **Context windows**
- **Co-occurrence**
- **Distributional semantics**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../22_one_hot_encoding/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../24_ppmi_matrix/README.md)

</div>
