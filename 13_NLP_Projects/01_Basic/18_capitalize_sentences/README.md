<div align="center">

# Capitalise Sentences

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 18 of 50 · Basic**

Uppercase the first letter after every sentence boundary.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../17_reverse_sentence/README.md) · [Next →](../19_title_case/README.md)

</div>

---

## ✨ What it does

Clean capitalisation makes generated or lowercased text easier to read. A regex callback lets us find each sentence start.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/18_capitalize_sentences
python capitalize_sentences.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Before: nlp is fun. it powers search engines! can we build a chatbot? yes, we can.
After : Nlp is fun. It powers search engines! Can we build a chatbot? Yes, we can.
```

## 🔍 How it works

1. Find the start of the string and every position after . ! or ?.
2. Uppercase the letter at each match with a callback.
3. Print the repaired paragraph.

## 🧩 Key concepts

- **re.sub callbacks**
- **Sentence boundaries**
- **Capitalisation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../17_reverse_sentence/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../19_title_case/README.md)

</div>
