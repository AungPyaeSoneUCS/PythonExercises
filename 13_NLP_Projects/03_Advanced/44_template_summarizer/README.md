<div align="center">

# Template-Based Summarizer

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 44 of 50 · Advanced**

Generate a short abstractive-style summary from keywords.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../43_mmr_summarizer/README.md) · [Next →](../45_retrieval_qa/README.md)

</div>

---

## ✨ What it does

Abstractive summaries do not have to start with a neural model. A template that combines the document's top keywords can produce a readable gist.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/44_template_summarizer
python template_summarizer.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Top keywords: ['language', 'search', 'models', 'evaluation', 'engines']
Lead sentence: Natural language processing is used by search engines to understand queries.

Generated summary:
This text is about language and search. It highlights models, evaluation and engines. Key point: Natural language processing is used by search engines to understand queries.

Compression: 0.48 of original length
```

## 🔍 How it works

1. Score keywords with term frequency and document frequency.
2. Pick the leading sentence as context.
3. Fill a summary template with the keywords and the main topic.

## 🧩 Key concepts

- **Abstractive summarisation**
- **Keyword scoring**
- **Templates**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../43_mmr_summarizer/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../45_retrieval_qa/README.md)

</div>
