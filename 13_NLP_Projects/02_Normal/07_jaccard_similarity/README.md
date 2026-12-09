<div align="center">

# Jaccard Similarity

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 07 of 50 · Normal**

Measure overlap between two word sets.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../06_cosine_similarity/README.md) · [Next →](../08_dice_coefficient/README.md)

</div>

---

## ✨ What it does

Jaccard similarity divides the size of the intersection by the size of the union. It is simple, interpretable and useful for near-duplicate detection.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/07_jaccard_similarity
python jaccard_similarity.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
A: the cat sat on the warm mat
B: the cat slept on the soft mat
Jaccard similarity: 0.5
Shared words: ['cat', 'mat', 'on', 'the']
```

## 🔍 How it works

1. Tokenize both sentences into lowercase word sets.
2. Compute the intersection and the union.
3. Divide the intersection size by the union size.

## 🧩 Key concepts

- **Set intersection**
- **Set union**
- **Overlap metrics**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Test the metric on near-duplicate and unrelated sentences to see the contrast.

---

<div align="center">

[← Previous](../06_cosine_similarity/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../08_dice_coefficient/README.md)

</div>
