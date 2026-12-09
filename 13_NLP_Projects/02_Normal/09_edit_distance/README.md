<div align="center">

# Levenshtein Edit Distance

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 09 of 50 · Normal**

Compute the minimum insertions, deletions and substitutions.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../08_dice_coefficient/README.md) · [Next →](../10_hamming_distance/README.md)

</div>

---

## ✨ What it does

Edit distance powers spelling correction, fuzzy search and DNA alignment. Dynamic programming fills a table of prefix distances.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/09_edit_distance
python edit_distance.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
kitten     -> sitting    distance=3
flaw       -> lawn       distance=2
language   -> languages  distance=1
```

## 🔍 How it works

1. Create a table with one row per prefix of the first word.
2. Fill each cell from its left, top and diagonal neighbours.
3. The bottom-right cell is the edit distance.

## 🧩 Key concepts

- **Dynamic programming**
- **Levenshtein distance**
- **Fuzzy matching**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Test the metric on near-duplicate and unrelated sentences to see the contrast.

---

<div align="center">

[← Previous](../08_dice_coefficient/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../10_hamming_distance/README.md)

</div>
