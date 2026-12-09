<div align="center">

# Top N Words

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 08 of 50 · Basic**

Rank a document's words and show the top five.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../07_word_frequency/README.md) · [Next →](../09_unique_words/README.md)

</div>

---

## ✨ What it does

A top-N list is a quick summary of what a document is about. This project adds a minimum length filter so short function words do not dominate.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/08_top_words
python top_words.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Top words:
1. data         5
2. science      2
3. questions    2
4. uses         1
5. answer       1
```

## 🔍 How it works

1. Count lowercase word tokens.
2. Filter out words shorter than three letters.
3. Print the five highest counts.

## 🧩 Key concepts

- **Counter.most_common**
- **Ranking**
- **Minimum length filters**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../07_word_frequency/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../09_unique_words/README.md)

</div>
