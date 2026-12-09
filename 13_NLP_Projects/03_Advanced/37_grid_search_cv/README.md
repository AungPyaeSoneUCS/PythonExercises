<div align="center">

# Grid Search with Cross-Validation

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 37 of 50 · Advanced**

Search smoothing values with k-fold cross-validation.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../36_nlp_pipeline_class/README.md) · [Next →](../38_cross_validation/README.md)

</div>

---

## ✨ What it does

Grid search trains a model for every hyper-parameter combination and keeps the one with the best cross-validated score.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/37_grid_search_cv
python grid_search_cv.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
smoothing=0.01  fold scores=[0.75, 0.75, 0.5] mean=0.667
smoothing=0.1   fold scores=[0.75, 0.75, 0.5] mean=0.667
smoothing=1.0   fold scores=[0.75, 0.75, 0.5] mean=0.667
smoothing=10.0  fold scores=[0.75, 0.75, 0.5] mean=0.667
Best smoothing=10.0 mean accuracy=0.667
```

## 🔍 How it works

1. Define a small grid of smoothing values.
2. Evaluate each value with three-fold cross-validation.
3. Report every score and select the best setting.

## 🧩 Key concepts

- **Hyper-parameters**
- **Grid search**
- **Cross-validation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Wrap the core function in a loop and process a whole text file line by line.

---

<div align="center">

[← Previous](../36_nlp_pipeline_class/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../38_cross_validation/README.md)

</div>
