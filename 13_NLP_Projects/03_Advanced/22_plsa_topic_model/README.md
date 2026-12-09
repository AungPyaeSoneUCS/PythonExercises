<div align="center">

# PLSA Topic Model

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 22 of 50 · Advanced**

Estimate topics with expectation maximisation.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../21_nmf_topic_model/README.md) · [Next →](../23_agglomerative_clustering/README.md)

</div>

---

## ✨ What it does

Probabilistic latent semantic analysis models documents as mixtures of topics. The EM algorithm alternates between responsibilities and parameter updates.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/22_plsa_topic_model
python plsa_topic_model.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Topic 1: cat(0.08), dog(0.08), goal(0.08), market(0.08), match(0.08)
Topic 2: cat(0.08), dog(0.08), goal(0.08), market(0.08), match(0.08)
Topic 3: cat(0.08), dog(0.08), goal(0.08), market(0.08), match(0.08)
Log-likelihood first/last: -91.36 -90.16
Topic prior: [0.333, 0.333, 0.333]
```

## 🔍 How it works

1. Initialise topic, document-topic and word-topic distributions.
2. Compute posterior topic responsibilities for each word.
3. Update parameters and print the converged topics.

## 🧩 Key concepts

- **PLSA**
- **Expectation maximisation**
- **Latent variables**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../21_nmf_topic_model/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../23_agglomerative_clustering/README.md)

</div>
