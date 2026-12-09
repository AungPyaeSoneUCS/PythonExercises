<div align="center">

# Label Propagation

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 27 of 50 · Advanced**

Spread labels through a similarity graph of documents.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../26_pagerank_word_graph/README.md) · [Next →](../28_active_learning/README.md)

</div>

---

## ✨ What it does

Label propagation is a semi-supervised method: a few labelled nodes spread their labels to nearby unlabelled nodes. It is useful when labels are expensive.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/27_label_propagation
python label_propagation.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
0: pos      (known    ) great fun movie with brilliant acting
1: pos      (known    ) delightful film and amazing story
2: pos      (predicted) loved the brilliant acting and fun
3: neg      (known    ) hated the boring film with dull acting
4: neg      (known    ) terrible movie and awful story
5: neg      (predicted) hated the weak performances
6: finance  (known    ) stock market prices rose today
7: finance  (known    ) trading shares and market profit
8: finance  (predicted) investors watch market prices
```

## 🔍 How it works

1. Build a document similarity graph.
2. Fix the known labels and leave the rest unlabelled.
3. Repeatedly average neighbour labels until predictions stabilise.

## 🧩 Key concepts

- **Semi-supervised learning**
- **Graph propagation**
- **Similarity**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add a new class or a few noisy examples and check whether accuracy holds up.

---

<div align="center">

[← Previous](../26_pagerank_word_graph/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../28_active_learning/README.md)

</div>
