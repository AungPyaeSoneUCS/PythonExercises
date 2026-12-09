<div align="center">

# SIF Sentence Embeddings

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 19 of 50 · Advanced**

Weight word vectors by frequency and remove the top principal component.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../18_doc_embeddings/README.md) · [Next →](../20_lda_topic_model/README.md)

</div>

---

## ✨ What it does

Smooth inverse frequency (SIF) beats plain averaging because rare words matter more. Removing the first principal component also filters common discourse direction.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/19_sentence_embeddings_sif
python sentence_embeddings_sif.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## 🖥️ Example output

```text
Sentence pairs (raw SIF / component removed):
  0-1: 0.979 / 0.964
  0-2: 0.710 / 0.976
  0-3: 0.330 / -0.034
  1-2: 0.669 / 0.929
  1-3: 0.479 / 0.194
  2-3: -0.007 / 0.037
the cat drinks milk            -> [-0.01  0.01  0.    0.  ]
the dog drinks water           -> [-0.01  0.01  0.    0.01]
the car drives on the road     -> [-0.02  0.02  0.    0.  ]
a pet needs food               -> [ 0.    0.   -0.    0.01]
```

## 🔍 How it works

1. Compute word probabilities from a corpus.
2. Average word vectors weighted by a / (a + p(word)).
3. Remove the first principal component and compare sentences.

## 🧩 Key concepts

- **SIF weighting**
- **Principal components**
- **Sentence vectors**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Try different dimensions or hyper-parameters and watch how the numbers change.

---

<div align="center">

[← Previous](../18_doc_embeddings/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../20_lda_topic_model/README.md)

</div>
