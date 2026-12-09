<div align="center">

# Sentence Similarity

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 43 of 50 · Normal**

Compare two sentences with TF-IDF and cosine similarity.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../42_regex_ner_money/README.md) · [Next →](../44_document_rank/README.md)

</div>

---

## ✨ What it does

TF-IDF weights terms by importance, and cosine compares the resulting vectors. This is the same idea used by search engines every day.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/43_sentence_similarity
python sentence_similarity.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vocabulary: ['a', 'cat', 'mat', 'on', 'resting', 'sat', 'soft', 'the', 'warm', 'was']
Similarity: 0.438
```

## 🔍 How it works

1. Tokenize both sentences and build a shared vocabulary.
2. Compute TF-IDF weights for each sentence.
3. Measure the cosine similarity between the vectors.

## 🧩 Key concepts

- **TF-IDF**
- **Cosine similarity**
- **Sentence matching**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Test the metric on near-duplicate and unrelated sentences to see the contrast.

---

<div align="center">

[← Previous](../42_regex_ner_money/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../44_document_rank/README.md)

</div>
