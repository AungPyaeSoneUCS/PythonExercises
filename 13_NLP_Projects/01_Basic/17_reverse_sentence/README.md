<div align="center">

# Reverse Sentence Order

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 17 of 50 · Basic**

Put the words of a sentence into reverse order.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../16_reverse_words/README.md) · [Next →](../18_capitalize_sentences/README.md)

</div>

---

## ✨ What it does

Reversing word order is different from reversing letters. It is a clean way to practise the relationship between lists and sentences.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/17_reverse_sentence
python reverse_sentence.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Original: The quick brown fox jumps over the lazy dog
Reversed: dog lazy the over jumps fox brown quick The
Word count: 9
```

## 🔍 How it works

1. Split the sentence on whitespace.
2. Reverse the resulting list.
3. Join the list with single spaces.

## 🧩 Key concepts

- **Lists**
- **reversed**
- **Joining strings**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../16_reverse_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../18_capitalize_sentences/README.md)

</div>
