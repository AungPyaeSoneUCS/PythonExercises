<div align="center">

# Text Augmentation

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 41 of 50 · Advanced**

Create training variants with synonym replacement and edits.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../40_roc_auc/README.md) · [Next →](../42_perplexity_evaluation/README.md)

</div>

---

## ✨ What it does

Augmentation increases the diversity of small datasets. Simple operations such as synonym replacement, word swapping and deletion can reduce overfitting.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/41_text_augmentation
python text_augmentation.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Original      : the quick brown fox jumps over the lazy dog
Synonyms      : the rapid tan fox jumps over the lazy dog
Word swap     : brown quick the lazy jumps over the fox dog
Deletion      : quick brown fox jumps the lazy dog
Combined 1    : lazy quick dark fox springs over the the dog
Combined 2    : the quick brown dog hops over the fox sleepy
Combined 3    : the quick dark fox lazy dog the leaps over
```

## 🔍 How it works

1. Define a small thesaurus of interchangeable words.
2. Apply synonym replacement, random swaps and random deletion.
3. Print several augmented versions of the same sentence.

## 🧩 Key concepts

- **Data augmentation**
- **Synonym replacement**
- **Regularisation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../40_roc_auc/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../42_perplexity_evaluation/README.md)

</div>
