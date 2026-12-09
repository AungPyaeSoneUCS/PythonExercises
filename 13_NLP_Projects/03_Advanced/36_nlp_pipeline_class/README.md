<div align="center">

# Composable NLP Pipeline

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 36 of 50 · Advanced**

Chain text processing steps behind one fit-transform interface.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../35_tfidf_vectorizer_class/README.md) · [Next →](../37_grid_search_cv/README.md)

</div>

---

## ✨ What it does

Production NLP code is built from reusable steps. This project implements small transformer classes and a pipeline that composes them.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/36_nlp_pipeline_class
python nlp_pipeline_class.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Input: The quick brown foxes were JUMPING over the lazy dogs, and they kept running!
Trace:
  Lowercase        -> the quick brown foxes were jumping over the lazy dogs, and they kept running!
  Tokenize         -> ['the', 'quick', 'brown', 'foxes', 'were', 'jumping', 'over', 'the', 'lazy', 'dogs', 'and', 'they', 'kept', 'running']
  RemoveStopwords  -> ['quick', 'brown', 'foxes', 'jumping', 'lazy', 'dogs', 'they', 'kept', 'running']
  Stem             -> ['quick', 'brown', 'fox', 'jump', 'lazy', 'dog', 'they', 'kept', 'runn']
Result: ['quick', 'brown', 'fox', 'jump', 'lazy', 'dog', 'they', 'kept', 'runn']
Tokens: 9
```

## 🔍 How it works

1. Define lowercasing, tokenising, stopword removal and stemming steps.
2. Compose them in a pipeline object.
3. Run the pipeline and inspect the intermediate stages.

## 🧩 Key concepts

- **Pipelines**
- **Composition**
- **Preprocessing steps**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../35_tfidf_vectorizer_class/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../37_grid_search_cv/README.md)

</div>
