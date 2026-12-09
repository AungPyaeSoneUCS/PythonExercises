<div align="center">

# Gunning Fog Index

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 35 of 50 · Normal**

Estimate readability from long words and sentence length.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../34_flesch_kincaid_grade/README.md) · [Next →](../36_smog_index/README.md)

</div>

---

## ✨ What it does

The Gunning Fog index treats words with three or more syllables as complex. A high index suggests dense, formal prose.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/35_gunning_fog
python gunning_fog.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Words: 18  Sentences: 3
Complex words: 10 ['implementation', 'demonstrates', 'considerable', 'sophistication', 'Engineers', 'evaluate', 'performance', 'systematically', 'communicates', 'audience']
Gunning fog index: 24.6
```

## 🔍 How it works

1. Count words and sentences.
2. Mark words with at least three syllables.
3. Apply 0.4 * (words/sentences + 100 * complex/words).

## 🧩 Key concepts

- **Complex words**
- **Readability**
- **Fog index**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../34_flesch_kincaid_grade/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../36_smog_index/README.md)

</div>
