<div align="center">

# Word Length Histogram

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 34 of 50 · Basic**

Show the distribution of word lengths as a text bar chart.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../33_mask_phone_numbers/README.md) · [Next →](../35_letter_frequency/README.md)

</div>

---

## ✨ What it does

A histogram makes it easy to see whether a text relies on short or long words. This version draws bars with plain characters.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/34_word_length_histogram
python word_length_histogram.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Word length histogram
 3 | ##### (5)
 4 | ####### (7)
 5 | ###### (6)
 6 | ## (2)
12 | # (1)
```

## 🔍 How it works

1. Tokenize the words and compute each length.
2. Count how many words have each length.
3. Print one bar per length using # characters.

## 🧩 Key concepts

- **Histograms**
- **Text charts**
- **Counter**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../33_mask_phone_numbers/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../35_letter_frequency/README.md)

</div>
