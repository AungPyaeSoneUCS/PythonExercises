<div align="center">

# Tokenize Words

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 01 of 50 · Basic**

Split a paragraph into clean word tokens with a regular expression.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Start of level](../README.md) · [Next →](../02_sentence_tokenize/README.md)

</div>

---

## ✨ What it does

Tokenization is the first step in almost every NLP pipeline. This project extracts words while dropping punctuation and reports the token count.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/01_tokenize_words
python tokenize_words.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Text: Natural language processing turns messy text into useful structure. It is fun to build small NLP tools!
Tokens: ['Natural', 'language', 'processing', 'turns', 'messy', 'text', 'into', 'useful', 'structure', 'It', 'is', 'fun', 'to', 'build', 'small', 'NLP', 'tools']
Token count: 17
Unique tokens: 17
```

## 🔍 How it works

1. Define a regular expression that matches letters and apostrophes.
2. Apply it to the sample paragraph with re.findall.
3. Print the token list and its length.

## 🧩 Key concepts

- **Regular expressions**
- **Word tokenization**
- **Text normalisation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Start of level](../README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../02_sentence_tokenize/README.md)

</div>
