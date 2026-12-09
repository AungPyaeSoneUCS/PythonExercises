<div align="center">

# Hamming Distance

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 10 of 50 · Normal**

Count positions where two equal-length strings differ.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../09_edit_distance/README.md) · [Next →](../11_longest_common_subsequence/README.md)

</div>

---

## ✨ What it does

Hamming distance only applies to strings of the same length. It is used for error detection and simple binary comparisons.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/10_hamming_distance
python hamming_distance.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
karolin    vs kathrin    distance=3
1011101    vs 1001001    distance=2
abc        vs abc        distance=0
```

## 🔍 How it works

1. Check that both strings have the same length.
2. Compare characters at each position.
3. Count the differences.

## 🧩 Key concepts

- **Position-wise comparison**
- **Validation**
- **Error detection**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Test the metric on near-duplicate and unrelated sentences to see the contrast.

---

<div align="center">

[← Previous](../09_edit_distance/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../11_longest_common_subsequence/README.md)

</div>
