<div align="center">

# Estimate Syllable Counts

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 15 of 50 · Basic**

Estimate syllables per word with a vowel-group heuristic.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../14_count_vowels_consonants/README.md) · [Next →](../16_reverse_words/README.md)

</div>

---

## ✨ What it does

Syllable counts feed readability formulas. This approximation groups consecutive vowels and adjusts for a silent final e.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/15_count_syllables
python count_syllables.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Beautiful       3
language        2
carries         2
complicated     4
ideas           2
with            1
remarkable      4
ease            1
Readers         2
appreciate      3
simple          2
sentences       3
Total syllables: 37
Average: 2.47
```

## 🔍 How it works

1. Lowercase each word and remove non-letters.
2. Count groups of adjacent vowels.
3. Subtract a silent final e when appropriate.

## 🧩 Key concepts

- **Vowel groups**
- **Heuristic rules**
- **Readability building blocks**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../14_count_vowels_consonants/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../16_reverse_words/README.md)

</div>
