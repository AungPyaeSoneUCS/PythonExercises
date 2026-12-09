<div align="center">

# Rank Collocations with PMI

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 04 of 50 · Normal**

Use pointwise mutual information to find strong word pairs.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../03_trigram_frequency/README.md) · [Next →](../05_tf_idf/README.md)

</div>

---

## ✨ What it does

PMI compares how often two words appear together with how often they would appear together by chance. High PMI indicates a meaningful collocation.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/04_collocations_pmi
python collocations_pmi.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
machine learning       count=5  PMI=2.24
deep learning       count=2  PMI=2.24
```

## 🔍 How it works

1. Count words and bigrams in the corpus.
2. Compute PMI as log2(pair probability / product of word probabilities).
3. Filter rare pairs and print the highest scores.

## 🧩 Key concepts

- **Pointwise mutual information**
- **Probability**
- **Logarithms**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../03_trigram_frequency/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../05_tf_idf/README.md)

</div>
