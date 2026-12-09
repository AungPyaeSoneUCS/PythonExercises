<div align="center">

# Advanced Syllable Counter

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 37 of 50 · Normal**

Handle silent e, consonant-le and vowel groups more carefully.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../36_smog_index/README.md) · [Next →](../38_pos_tag_rules/README.md)

</div>

---

## ✨ What it does

A better syllable heuristic improves every readability score. This version adds rules for silent e, le endings and y as a vowel.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/37_syllable_counter_advanced
python syllable_counter_advanced.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
language        2
processing      3
simple          3
table           3
rhythm          1
beautiful       3
science         1
fire            1
candle          3
extraordinary   5
Average: 2.5
```

## 🔍 How it works

1. Lowercase and keep letters only.
2. Count vowel groups, treating y as a vowel.
3. Adjust for silent final e and consonant-le endings.

## 🧩 Key concepts

- **Syllable rules**
- **Heuristics**
- **Readability**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../36_smog_index/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../38_pos_tag_rules/README.md)

</div>
