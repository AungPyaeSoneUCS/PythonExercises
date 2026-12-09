<div align="center">

# k-Fold Cross-Validation

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 38 of 50 · Advanced**

Evaluate a text classifier across several train-test splits.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../37_grid_search_cv/README.md) · [Next →](../39_classification_metrics/README.md)

</div>

---

## ✨ What it does

A single split can be lucky or unlucky. k-fold cross-validation rotates the test fold so every example is used for evaluation exactly once.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/38_cross_validation
python cross_validation.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Fold 1: train=11 test=3 accuracy=0.000
Fold 2: train=11 test=3 accuracy=0.333
Fold 3: train=11 test=3 accuracy=0.000
Fold 4: train=9 test=5 accuracy=0.600
Mean accuracy=0.233 std=0.252
```

## 🔍 How it works

1. Shuffle the labelled examples with a fixed seed.
2. Split them into k folds.
3. Train and test on each rotation and report mean accuracy.

## 🧩 Key concepts

- **Cross-validation**
- **Model evaluation**
- **Variance**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../37_grid_search_cv/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../39_classification_metrics/README.md)

</div>
