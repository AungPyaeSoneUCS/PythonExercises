<div align="center">

# Sort Words by Length

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 44 of 50 · Basic**

Order distinct words from shortest to longest.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../43_sort_words/README.md) · [Next →](../45_acronym_builder/README.md)

</div>

---

## ✨ What it does

Length sorting is useful for readability analysis and for building progressive vocabulary exercises.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/44_sort_words_by_length
python sort_words_by_length.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
 1  A
 3  and
 4  data
 4  from
 4  more
 4  that
 4  with
 5  model
 6  better
 6  learns
 7  improve
 8  examples
 8  language
 8  patterns
 8  produces
10  evaluation
11  predictions
Shown: 17 of 17
```

## 🔍 How it works

1. Extract distinct words.
2. Sort by length and then alphabetically for ties.
3. Print the ordered list with lengths.

## 🧩 Key concepts

- **Tuple sorting**
- **Tie-breaking**
- **Vocabulary**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../43_sort_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../45_acronym_builder/README.md)

</div>
