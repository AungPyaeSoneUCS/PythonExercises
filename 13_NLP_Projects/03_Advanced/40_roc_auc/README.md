<div align="center">

# ROC Curve and AUC

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 40 of 50 · Advanced**

Evaluate a scorer across every threshold with ROC and AUC.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../39_classification_metrics/README.md) · [Next →](../41_text_augmentation/README.md)

</div>

---

## ✨ What it does

A classifier score can be thresholded at many points. The ROC curve plots true positive rate against false positive rate, and AUC summarises it.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/40_roc_auc
python roc_auc.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Threshold walk (FPR, TPR):
  FPR=0.00 TPR=0.00
  FPR=0.00 TPR=0.17
  FPR=0.00 TPR=0.33
  FPR=0.00 TPR=0.50
  FPR=0.00 TPR=0.67
  FPR=0.25 TPR=0.67
  FPR=0.25 TPR=0.83
  FPR=0.50 TPR=0.83
  FPR=0.50 TPR=1.00
  FPR=0.75 TPR=1.00
  FPR=1.00 TPR=1.00
AUC: 0.875
Accuracy at 0.5: 0.7
Best threshold point: (0.0, 0.6666666666666666)
```

## 🔍 How it works

1. Sort examples by predicted score.
2. Compute TPR and FPR at every threshold.
3. Integrate the curve with the trapezoid rule to get AUC.

## 🧩 Key concepts

- **ROC curves**
- **AUC**
- **Thresholds**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../39_classification_metrics/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../41_text_augmentation/README.md)

</div>
