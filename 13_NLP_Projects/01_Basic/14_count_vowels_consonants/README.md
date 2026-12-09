<div align="center">

# Count Vowels and Consonants

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 14 of 50 · Basic**

Separate letters into vowels and consonants and count each group.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../13_shortest_words/README.md) · [Next →](../15_count_syllables/README.md)

</div>

---

## ✨ What it does

Vowel and consonant counts are a gentle introduction to character classes and are handy for syllable and readability heuristics.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/14_count_vowels_consonants
python count_vowels_consonants.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vowels: 23
Consonants: 38
Vowel share: 37.7%
```

## 🔍 How it works

1. Lowercase the text and keep alphabetic characters.
2. Compare each letter against the vowel set.
3. Print totals and the vowel share.

## 🧩 Key concepts

- **Character classes**
- **Set membership**
- **Percentage shares**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../13_shortest_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../15_count_syllables/README.md)

</div>
