<div align="center">

# LDA Topic Model

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 20 of 50 · Advanced**

Discover latent topics with collapsed Gibbs sampling.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../19_sentence_embeddings_sif/README.md) · [Next →](../21_nmf_topic_model/README.md)

</div>

---

## ✨ What it does

Latent Dirichlet allocation models each document as a mixture of topics and each topic as a distribution over words. Gibbs sampling estimates both.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/20_lda_topic_model
python lda_topic_model.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Topic 1: team, score, player, match, goal, football
Topic 2: pet, food, cat, water, milk, fish
Topic 3: trading, stock, shares, profit, market, price
Document mixtures:
  doc 1: T1=0.00, T2=1.00, T3=0.00
  doc 2: T1=0.00, T2=1.00, T3=0.00
  doc 3: T1=0.00, T2=0.00, T3=1.00
  doc 4: T1=0.00, T2=0.00, T3=1.00
  doc 5: T1=1.00, T2=0.00, T3=0.00
  doc 6: T1=1.00, T2=0.00, T3=0.00
  doc 7: T1=0.00, T2=1.00, T3=0.00
  doc 8: T1=0.00, T2=0.00, T3=1.00
```

## 🔍 How it works

1. Assign every token a random topic.
2. Repeatedly resample topics from conditional probabilities.
3. Print the highest probability words for each topic.

## 🧩 Key concepts

- **Topic models**
- **Gibbs sampling**
- **Dirichlet priors**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../19_sentence_embeddings_sif/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../21_nmf_topic_model/README.md)

</div>
