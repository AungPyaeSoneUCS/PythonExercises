<div align="center">

# Smith-Waterman Local Alignment

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 31 of 50 · Advanced**

Find the best matching local region between two strings.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../30_needleman_wunsch/README.md) · [Next →](../32_bpe_tokenizer/README.md)

</div>

---

## ✨ What it does

Smith-Waterman is like Needleman-Wunsch but scores reset to zero, so it finds the strongest local match instead of aligning everything.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/31_smith_waterman
python smith_waterman.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
First : GGTTGACTA
Second: TGTTACGG
Local match: GTTGAC
             GTT-AC
Best local score: 8

First : natural language
Second: the language model
Local match:  language
              language
Best local score: 18
```

## 🔍 How it works

1. Initialise the matrix with zeros.
2. Score matches and mismatches, clamping negative values to zero.
3. Trace back from the highest scoring cell.

## 🧩 Key concepts

- **Local alignment**
- **Dynamic programming**
- **Subsequence matching**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../30_needleman_wunsch/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../32_bpe_tokenizer/README.md)

</div>
