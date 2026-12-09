<div align="center">

# Custom Stopword Filtering

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 19 of 50 · Normal**

Protect negations while removing ordinary stopwords.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../18_lemmatize_rules/README.md) · [Next →](../20_bag_of_words/README.md)

</div>

---

## ✨ What it does

Naive stopword removal can delete not and never, flipping sentiment. A custom list keeps negation words and drops the rest.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/19_stopword_filter_custom
python stopword_filter_custom.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Naive : ['movie', 'not', 'good', 'plot', 'never', 'exciting', 'cast', 'fine']
Custom: ['movie', 'not', 'good', 'plot', 'never', 'exciting', 'cast', 'fine']
```

## 🔍 How it works

1. Define a default stopword set and a protection set.
2. Remove stopwords unless they appear in the protection set.
3. Compare the filtered sentence with the naive version.

## 🧩 Key concepts

- **Stopwords**
- **Negation**
- **Domain-specific rules**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../18_lemmatize_rules/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../20_bag_of_words/README.md)

</div>
