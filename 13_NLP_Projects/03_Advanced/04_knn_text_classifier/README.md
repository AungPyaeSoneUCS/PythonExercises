<div align="center">

# k-Nearest Neighbour Classifier

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 04 of 50 · Advanced**

Classify text by the labels of its nearest vector neighbours.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../03_perceptron_classifier/README.md) · [Next →](../05_decision_tree_classifier/README.md)

</div>

---

## ✨ What it does

k-NN keeps the training examples and compares new documents with them. It needs no training phase and handles non-linear boundaries naturally.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/04_knn_text_classifier
python knn_text_classifier.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
fun and delightful     predicted=pos  expected=pos
    pos  0.333
    pos  0.333
    pos  0.289
boring waste           predicted=neg  expected=neg
    neg  0.408
    neg  0.408
    pos  0.000
great acting           predicted=pos  expected=pos
    pos  0.408
    neg  0.408
    pos  0.354
awful film             predicted=neg  expected=neg
    pos  0.408
    neg  0.408
    neg  0.408
```

## 🔍 How it works

1. Vectorise documents as binary bags of words.
2. Compare a test document with every training document using cosine similarity.
3. Take the k nearest neighbours and use a majority vote.

## 🧩 Key concepts

- **k-NN**
- **Cosine similarity**
- **Majority voting**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add a new class or a few noisy examples and check whether accuracy holds up.

---

<div align="center">

[← Previous](../03_perceptron_classifier/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../05_decision_tree_classifier/README.md)

</div>
