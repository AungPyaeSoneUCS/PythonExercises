<div align="center">

# Trigram Frequency

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 03 of 50 · Normal**

Find repeated three-word sequences in text.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../02_bigram_frequency/README.md) · [Next →](../04_collocations_pmi/README.md)

</div>

---

## ✨ What it does

Trigrams capture slightly longer context than bigrams. They are useful for spotting stock phrases and for building simple language models.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/03_trigram_frequency
python trigram_frequency.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Unique trigrams: 16
the quick brown                  3
quick brown fox                  2
the lazy dog                     2
lazy dog the                     2
dog the quick                    2
brown fox jumps                  1
fox jumps over                   1
jumps over the                   1
```

## 🔍 How it works

1. Tokenize the corpus into lowercase words.
2. Group each word with the next two words.
3. Count and rank the trigrams.

## 🧩 Key concepts

- **Trigrams**
- **Tuple keys**
- **Frequency ranking**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../02_bigram_frequency/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../04_collocations_pmi/README.md)

</div>
