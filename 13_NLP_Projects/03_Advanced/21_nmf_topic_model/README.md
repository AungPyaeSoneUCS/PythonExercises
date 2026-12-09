<div align="center">

# NMF Topic Model

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 21 of 50 · Advanced**

Factorise a TF-IDF matrix to reveal topic words.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../20_lda_topic_model/README.md) · [Next →](../22_plsa_topic_model/README.md)

</div>

---

## ✨ What it does

Non-negative matrix factorisation splits a document-term matrix into document-topic and topic-term matrices. Multiplicative updates keep every value non-negative.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/21_nmf_topic_model
python nmf_topic_model.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## 🖥️ Example output

```text
Topic words:
  Topic 1: team, match, player, score, football, goal
  Topic 2: food, cat, pet, milk, dog, water
  Topic 3: trading, stock, profit, shares, market, price
Document loadings:
  doc 1: T1=0.00, T2=1.38, T3=0.00
  doc 2: T1=0.00, T2=1.28, T3=0.00
  doc 3: T1=0.00, T2=0.00, T3=1.77
  doc 4: T1=0.00, T2=0.00, T3=1.77
  doc 5: T1=2.03, T2=0.00, T3=0.00
  doc 6: T1=2.03, T2=0.00, T3=0.00
  doc 7: T1=0.00, T2=1.38, T3=0.00
  doc 8: T1=0.00, T2=0.00, T3=1.82
Reconstruction error: 0.804
```

## 🔍 How it works

1. Build a TF-IDF document-term matrix.
2. Initialise non-negative W and H matrices.
3. Apply multiplicative updates and print the top words per topic.

## 🧩 Key concepts

- **NMF**
- **TF-IDF**
- **Multiplicative updates**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Try different dimensions or hyper-parameters and watch how the numbers change.

---

<div align="center">

[← Previous](../20_lda_topic_model/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../22_plsa_topic_model/README.md)

</div>
