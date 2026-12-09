<div align="center">

# Remove Stopwords

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 05 of 50 · Basic**

Filter out common words that carry little topical meaning.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../04_remove_punctuation/README.md) · [Next →](../06_char_frequency/README.md)

</div>

---

## ✨ What it does

Stopwords such as the, is and and appear everywhere, so they add noise to keyword and similarity calculations. A compact built-in list keeps this project dependency-free.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/05_remove_stopwords
python remove_stopwords.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Content words: ['quick', 'brown', 'fox', 'jumps', 'lazy', 'dog', 'dog', 'sleeps', 'fox', 'wild', 'animal', 'lives', 'forest']
Kept: 13
Most common: [('fox', 2), ('dog', 2), ('quick', 1), ('brown', 1), ('jumps', 1)]
```

## 🔍 How it works

1. Tokenize the sample text into lowercase words.
2. Drop tokens found in the stopword set.
3. Print the remaining content words.

## 🧩 Key concepts

- **Stopword lists**
- **Set membership**
- **Content words**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../04_remove_punctuation/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../06_char_frequency/README.md)

</div>
