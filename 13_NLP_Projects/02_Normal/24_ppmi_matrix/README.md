<div align="center">

# Positive PMI Matrix

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 24 of 50 · Normal**

Turn raw co-occurrence counts into positive association scores.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../23_cooccurrence_matrix/README.md) · [Next →](../25_svd_embeddings/README.md)

</div>

---

## ✨ What it does

PPMI replaces counts with max(0, log2(observed / expected)). This highlights genuinely associated words and suppresses accidental co-occurrences.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/24_ppmi_matrix
python ppmi_matrix.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
cat       0.00 1.58 0.00 0.00 0.58 0.00 1.58 0.00 0.00 1.58 0.00 0.00
chases    1.58 0.00 0.00 1.00 0.00 0.00 0.00 0.00 0.00 0.00 1.00 0.00
cheese    0.00 0.00 0.00 0.00 0.00 1.00 0.00 2.58 0.00 0.00 2.00 0.00
dog       0.00 1.00 0.00 0.00 1.00 0.42 0.00 0.00 2.00 0.00 0.00 2.00
drinks    0.58 0.00 0.00 1.00 0.00 0.00 0.00 0.00 0.00 2.58 0.00 2.58
eats      0.00 0.00 1.00 0.42 0.00 0.00 2.00 0.00 2.00 0.00 0.42 0.00
fish      1.58 0.00 0.00 0.00 0.00 2.00 0.00 0.00 0.00 0.00 0.00 0.00
likes     0.00 0.00 2.58 0.00 0.00 0.00 0.00 0.00 0.00 0.00 2.00 0.00
meat      0.00 0.00 0.00 2.00 0.00 2.00 0.00 0.00 0.00 0.00 0.00 0.00
milk      1.58 0.00 0.00 0.00 2.58 0.00 0.00 0.00 0.00 0.00 0.00 0.00
mouse     0.00 1.00 2.00 0.00 0.00 0.42 0.00 2.00 0.00 0.00 0.00 0.00
water     0.00 0.00 0.00 2.00 2.58 0.00 0.00 0.00 0.00 0.00 0.00 0.00
```

## 🔍 How it works

1. Build a co-occurrence matrix and row/column totals.
2. Compute PMI for every non-zero cell.
3. Clamp negative values to zero.

## 🧩 Key concepts

- **PMI**
- **Association scores**
- **Matrix algebra**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../23_cooccurrence_matrix/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../25_svd_embeddings/README.md)

</div>
