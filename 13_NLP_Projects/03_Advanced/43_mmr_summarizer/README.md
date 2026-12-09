<div align="center">

# MMR Extractive Summarizer

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 43 of 50 · Advanced**

Select summary sentences with maximal marginal relevance.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../42_perplexity_evaluation/README.md) · [Next →](../44_template_summarizer/README.md)

</div>

---

## ✨ What it does

MMR balances relevance to the query with novelty compared with already selected sentences. It reduces redundancy in extractive summaries.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/43_mmr_summarizer
python mmr_summarizer.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Selected 6: Good evaluation measures accuracy, fluency and usefulness.  score=0.244
Selected 1: Search engines use language models to rank documents.  score=0.158
Selected 2: Language models learn patterns from large text collections.  score=0.116

Summary:
 - Good evaluation measures accuracy, fluency and usefulness.
 - Search engines use language models to rank documents.
 - Language models learn patterns from large text collections.
```

## 🔍 How it works

1. Vectorise sentences with TF-IDF.
2. Score each candidate for relevance and redundancy.
3. Select the best trade-off repeatedly until the summary is long enough.

## 🧩 Key concepts

- **Maximal marginal relevance**
- **Extractive summarisation**
- **Redundancy**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../42_perplexity_evaluation/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../44_template_summarizer/README.md)

</div>
