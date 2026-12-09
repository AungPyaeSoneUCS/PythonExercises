<div align="center">

# Longest Common Subsequence

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 11 of 50 · Normal**

Find the longest sequence shared by two strings in order.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../10_hamming_distance/README.md) · [Next →](../12_longest_common_substring/README.md)

</div>

---

## ✨ What it does

LCS appears in diff tools, DNA analysis and plagiarism checks. Unlike substrings, the characters do not need to be contiguous.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/11_longest_common_subsequence
python longest_common_subsequence.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
A: AGGTAB
B: GXTXAYB
LCS: GTAB  length: 4
```

## 🔍 How it works

1. Build a table of prefix lengths.
2. Match characters or take the better neighbour.
3. Walk the table backwards to rebuild the subsequence.

## 🧩 Key concepts

- **Dynamic programming**
- **Backtracking**
- **Sequence alignment**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Test the metric on near-duplicate and unrelated sentences to see the contrast.

---

<div align="center">

[← Previous](../10_hamming_distance/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../12_longest_common_substring/README.md)

</div>
