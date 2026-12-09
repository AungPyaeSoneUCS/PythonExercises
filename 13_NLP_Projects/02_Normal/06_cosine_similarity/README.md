<div align="center">

# Cosine Similarity

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 06 of 50 · Normal**

Compare two documents by the angle between their term vectors.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../05_tf_idf/README.md) · [Next →](../07_jaccard_similarity/README.md)

</div>

---

## ✨ What it does

Cosine similarity ignores document length and measures shared direction. It is one of the most common similarity measures in NLP.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/06_cosine_similarity
python cosine_similarity.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Shared vocabulary: 11
Vector A: [1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 1]
Vector B: [0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0]
Cosine similarity: 0.4286
```

## 🔍 How it works

1. Build a vocabulary from both documents.
2. Create term-frequency vectors in the same order.
3. Compute the dot product divided by the product of magnitudes.

## 🧩 Key concepts

- **Vector spaces**
- **Dot product**
- **Cosine similarity**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Test the metric on near-duplicate and unrelated sentences to see the contrast.

---

<div align="center">

[← Previous](../05_tf_idf/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../07_jaccard_similarity/README.md)

</div>
