<div align="center">

# Dice Coefficient

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 08 of 50 · Normal**

Compare text using overlapping character bigrams.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../07_jaccard_similarity/README.md) · [Next →](../09_edit_distance/README.md)

</div>

---

## ✨ What it does

The Dice coefficient is twice the overlap divided by the total size of both sets. Character bigrams make it tolerant of small edits.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/08_dice_coefficient
python dice_coefficient.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
A: night bigrams: ['gh', 'ht', 'ig', 'ni']
B: nacht bigrams: ['ac', 'ch', 'ht', 'na']
Dice coefficient: 0.25
```

## 🔍 How it works

1. Build character bigram sets for both strings.
2. Count the shared bigrams.
3. Apply 2 * shared / (size A + size B).

## 🧩 Key concepts

- **Character bigrams**
- **Dice coefficient**
- **Fuzzy comparison**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Test the metric on near-duplicate and unrelated sentences to see the contrast.

---

<div align="center">

[← Previous](../07_jaccard_similarity/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../09_edit_distance/README.md)

</div>
