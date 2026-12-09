<div align="center">

# Full Text Normalisation Pipeline

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 50 of 50 · Normal**

Chain cleaning, tokenisation, stopword removal and stemming.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../49_metaphone_simple/README.md) · [End of level →](../README.md)

</div>

---

## ✨ What it does

Real NLP pipelines compose small steps. This project runs a sentence through lowercasing, punctuation removal, tokenisation, stopword filtering and stemming.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/50_text_normalize_pipeline
python text_normalize_pipeline.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
1. Lower   : the quick brown foxes were jumping over the lazy dogs, and they kept running!
2. Clean   : the quick brown foxes were jumping over the lazy dogs  and they kept running 
3. Tokens  : ['the', 'quick', 'brown', 'foxes', 'were', 'jumping', 'over', 'the', 'lazy', 'dogs', 'and', 'they', 'kept', 'running']
4. Content : ['quick', 'brown', 'foxes', 'jumping', 'lazy', 'dogs', 'kept', 'running']
5. Stems   : ['quick', 'brown', 'fox', 'jump', 'lazy', 'dog', 'kept', 'run']
```

## 🔍 How it works

1. Normalise case and strip punctuation.
2. Tokenize and remove stopwords.
3. Stem the remaining tokens and print each stage.

## 🧩 Key concepts

- **Pipelines**
- **Composition**
- **Preprocessing**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../49_metaphone_simple/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [End of level →](../README.md)

</div>
