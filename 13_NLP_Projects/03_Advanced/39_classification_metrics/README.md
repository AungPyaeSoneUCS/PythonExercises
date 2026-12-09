<div align="center">

# Classification Metrics Toolkit

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 39 of 50 · Advanced**

Compute a confusion matrix, precision, recall and F1.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../38_cross_validation/README.md) · [Next →](../40_roc_auc/README.md)

</div>

---

## ✨ What it does

Accuracy alone can hide poor performance on minority classes. A metrics toolkit reports per-class and macro-averaged scores.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/39_classification_metrics
python classification_metrics.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Confusion matrix (rows=true, cols=predicted):
            pos     neg neutral
pos           2       2       0
neg           1       3       0
neutral       1       0       3

Per class:
  pos     precision=0.500 recall=0.500 f1=0.500 support=4
  neg     precision=0.600 recall=0.750 f1=0.667 support=4
  neutral precision=1.000 recall=0.750 f1=0.857 support=4
Macro: {'precision': 0.7, 'recall': 0.667, 'f1': 0.675}
Accuracy: 0.667
```

## 🔍 How it works

1. Build the confusion matrix from true and predicted labels.
2. Compute precision, recall and F1 for each class.
3. Average the per-class scores to get macro metrics.

## 🧩 Key concepts

- **Confusion matrix**
- **Precision and recall**
- **Macro averaging**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../38_cross_validation/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../40_roc_auc/README.md)

</div>
