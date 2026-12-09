<div align="center">

# Character Frequency

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 06 of 50 · Basic**

Count the most common letters in a piece of text.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../05_remove_stopwords/README.md) · [Next →](../07_word_frequency/README.md)

</div>

---

## ✨ What it does

Letter frequencies reveal language patterns and are the basis of ciphers, typing analysis and simple text fingerprints.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/06_char_frequency
python char_frequency.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Total letters: 102
n:  12 (11.8%)
a:  11 (10.8%)
e:  11 (10.8%)
s:  11 (10.8%)
i:   9 ( 8.8%)
g:   8 ( 7.8%)
t:   7 ( 6.9%)
u:   5 ( 4.9%)
o:   5 ( 4.9%)
r:   4 ( 3.9%)
```

## 🔍 How it works

1. Keep only alphabetic characters and lowercase them.
2. Count with collections.Counter.
3. Print the ten most common letters.

## 🧩 Key concepts

- **collections.Counter**
- **Character filtering**
- **Frequency ranking**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../05_remove_stopwords/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../07_word_frequency/README.md)

</div>
