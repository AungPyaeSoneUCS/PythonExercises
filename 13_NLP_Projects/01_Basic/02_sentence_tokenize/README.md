<div align="center">

# Sentence Tokenizer

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 02 of 50 · Basic**

Break a paragraph into sentences using punctuation boundaries.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../01_tokenize_words/README.md) · [Next →](../03_lowercase_normalize/README.md)

</div>

---

## ✨ What it does

A simple sentence splitter looks for a full stop, question mark or exclamation mark followed by whitespace. It is a fast baseline before trying a statistical splitter.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/02_sentence_tokenize
python sentence_tokenize.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
1. NLP is fun.
2. It powers search engines!
3. Can we build a chatbot?
4. Yes, we can.
5. Dr.
6. Smith works on NLP too.
Sentence count: 6
```

## 🔍 How it works

1. Match sentence-ending punctuation followed by whitespace.
2. Split with a look-behind so the punctuation stays attached.
3. Drop empty fragments and print each sentence.

## 🧩 Key concepts

- **Look-behind regex**
- **Sentence segmentation**
- **List comprehensions**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../01_tokenize_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../03_lowercase_normalize/README.md)

</div>
