<div align="center">

# SMOG Readability Index

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 36 of 50 · Normal**

Estimate reading grade from polysyllabic words.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../35_gunning_fog/README.md) · [Next →](../37_syllable_counter_advanced/README.md)

</div>

---

## ✨ What it does

SMOG focuses on words with three or more syllables. It is often used for health communication because it is conservative.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/36_smog_index
python smog_index.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Words: 24  Sentences: 3
Polysyllables: 10
SMOG grade: 13.6
```

## 🔍 How it works

1. Count sentences and polysyllabic words.
2. Apply 1.043 * sqrt(30 * polysyllables / sentences) + 3.1291.
3. Round and print the grade estimate.

## 🧩 Key concepts

- **Polysyllables**
- **SMOG**
- **Health communication**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../35_gunning_fog/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../37_syllable_counter_advanced/README.md)

</div>
