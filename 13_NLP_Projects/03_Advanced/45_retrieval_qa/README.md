<div align="center">

# Retrieval Question Answering

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 45 of 50 · Advanced**

Answer questions by retrieving the most relevant fact sentence.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../44_template_summarizer/README.md) · [Next →](../46_semantic_search/README.md)

</div>

---

## ✨ What it does

Retrieval QA finds the passage that best matches a question and returns it as the answer. It is the first stage of many modern QA systems.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/45_retrieval_qa
python retrieval_qa.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Q: Who created Python?
A: The Python programming language was created by Guido van Rossum.  (score=5.41)
   runner-up: Word embeddings represent words as dense numeric vectors.

Q: What does tokenization do?
A: Tokenization splits text into words or subword pieces.  (score=2.70)
   runner-up: Word embeddings represent words as dense numeric vectors.

Q: Which model uses masked language modelling?
A: BERT is a Transformer model trained with masked language modelling.  (score=10.13)
   runner-up: The Python programming language was created by Guido van Rossum.

Q: How do word embeddings represent words?
A: Word embeddings represent words as dense numeric vectors.  (score=10.13)
   runner-up: Tokenization splits text into words or subword pieces.

Q: What does beam search keep while decoding?
A: Beam search keeps several candidate sequences while decoding.  (score=8.11)
   runner-up: Word embeddings represent words as dense numeric vectors.
```

## 🔍 How it works

1. Store a small knowledge base of fact sentences.
2. Score each fact against the question with token overlap and IDF.
3. Return the highest scoring sentence as the answer.

## 🧩 Key concepts

- **Question answering**
- **Retrieval**
- **Relevance scoring**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../44_template_summarizer/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../46_semantic_search/README.md)

</div>
