<div align="center">

# Longest Common Substring

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 12 of 50 · Normal**

Find the longest contiguous text shared by two strings.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../11_longest_common_subsequence/README.md) · [Next →](../13_fuzzy_match/README.md)

</div>

---

## ✨ What it does

A common substring must appear without gaps. The dynamic programme is similar to LCS but resets to zero on a mismatch.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/12_longest_common_substring
python longest_common_substring.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
A: natural language processing
B: language models process language
Longest common substring: ' language'  length: 9
```

## 🔍 How it works

1. Track the length of the current matching suffix.
2. Reset to zero when characters differ.
3. Remember the longest run and where it ended.

## 🧩 Key concepts

- **Contiguous matches**
- **Dynamic programming**
- **Substrings**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Test the metric on near-duplicate and unrelated sentences to see the contrast.

---

<div align="center">

[← Previous](../11_longest_common_subsequence/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../13_fuzzy_match/README.md)

</div>
