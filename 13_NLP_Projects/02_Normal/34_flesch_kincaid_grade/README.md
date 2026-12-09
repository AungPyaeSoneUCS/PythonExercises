<div align="center">

# Flesch-Kincaid Grade Level

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 34 of 50 · Normal**

Estimate the US school grade needed to read a passage.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../33_readability_flesch/README.md) · [Next →](../35_gunning_fog/README.md)

</div>

---

## ✨ What it does

This formula turns average sentence length and syllables per word into a grade level. It is widely used in education and content editing.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/34_flesch_kincaid_grade
python flesch_kincaid_grade.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Words: 25  Sentences: 3  Syllables: 48
Flesch-Kincaid grade: 10.3
```

## 🔍 How it works

1. Count words, sentences and syllables.
2. Apply 0.39 * words/sentences + 11.8 * syllables/words - 15.59.
3. Round the result to a grade level.

## 🧩 Key concepts

- **Grade level**
- **Readability formulas**
- **Text metrics**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../33_readability_flesch/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../35_gunning_fog/README.md)

</div>
