<div align="center">

# TextRank Sentence Ranking

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 28 of 50 · Normal**

Rank sentences with a graph-based PageRank-style algorithm.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../27_nearest_neighbors_words/README.md) · [Next →](../29_keyword_extraction_tfidf/README.md)

</div>

---

## ✨ What it does

TextRank treats sentences as nodes and similarity as edges. Repeatedly spreading rank through the graph surfaces the most central sentences.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/28_textrank_sentences
python textrank_sentences.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## 🖥️ Example output

```text
0.2497  Chatbots use NLP to understand user requests.
0.1766  Machine translation uses NLP to convert between languages.
0.1685  Search engines use NLP to rank documents and answer questions.
0.1607  Good NLP systems need clean data and careful evaluation.
0.0779  Natural language processing helps computers understand text.
0.0250  It combines linguistics with statistics and software engineering.
```

## 🔍 How it works

1. Build a sentence similarity matrix.
2. Normalise it into a transition matrix.
3. Iterate the rank vector until it converges.

## 🧩 Key concepts

- **PageRank**
- **Graph ranking**
- **Extractive summarisation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Try different dimensions or hyper-parameters and watch how the numbers change.

---

<div align="center">

[← Previous](../27_nearest_neighbors_words/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../29_keyword_extraction_tfidf/README.md)

</div>
