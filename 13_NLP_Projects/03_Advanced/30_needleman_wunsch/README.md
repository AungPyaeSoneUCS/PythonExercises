<div align="center">

# Needleman-Wunsch Alignment

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 30 of 50 · Advanced**

Align two strings globally with dynamic programming.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../29_noisy_channel_speller/README.md) · [Next →](../31_smith_waterman/README.md)

</div>

---

## ✨ What it does

Needleman-Wunsch finds the best global alignment allowing matches, mismatches and gaps. It is the foundation of biological sequence alignment.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/30_needleman_wunsch
python needleman_wunsch.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
First : GATTACA
Second: GCATGCU
Aligned: GATTACA
         GCATGCU
Score: 2
Matches: 3  Columns: 7

First : language
Second: luggage
Aligned: language
         l-uggage
Score: 6
Matches: 5  Columns: 8
```

## 🔍 How it works

1. Initialise the score matrix with gap penalties.
2. Fill each cell from the diagonal, top and left.
3. Trace back from the bottom-right corner to build the alignment.

## 🧩 Key concepts

- **Global alignment**
- **Dynamic programming**
- **Traceback**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../29_noisy_channel_speller/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../31_smith_waterman/README.md)

</div>
