<div align="center">

# Phrase-Based Dictionary Translator

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 48 of 50 · Advanced**

Translate short English phrases with greedy longest matching.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../47_intent_chatbot/README.md) · [Next →](../49_attention_numpy/README.md)

</div>

---

## ✨ What it does

Before neural translation, phrase-based systems looked up the longest matching phrase in a dictionary. This project demonstrates that idea on a tiny vocabulary.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/48_phrase_translator
python phrase_translator.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Dictionary entries: 20
EN: the cat drinks milk
ES: el gato bebe leche

EN: the dog eats fish
ES: el perro come pescado

EN: good morning and thank you
ES: buenos d�as y gracias

EN: natural language processing and machine learning
ES: procesamiento de lenguaje natural y aprendizaje autom�tico
```

## 🔍 How it works

1. Store English-to-Spanish phrases of different lengths.
2. At each position, try the longest phrase first.
3. Fall back to word-by-word translation and print the result.

## 🧩 Key concepts

- **Phrase-based translation**
- **Greedy matching**
- **Bilingual dictionaries**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../47_intent_chatbot/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../49_attention_numpy/README.md)

</div>
