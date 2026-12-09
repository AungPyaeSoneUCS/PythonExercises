<div align="center">

# Active Learning Simulation

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 28 of 50 · Advanced**

Choose the most uncertain examples to label next.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../27_label_propagation/README.md) · [Next →](../29_noisy_channel_speller/README.md)

</div>

---

## ✨ What it does

Active learning asks for labels only where the model is unsure. Uncertainty sampling picks the example with the highest predictive entropy.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/28_active_learning
python active_learning.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
labelled= 3 accuracy=0.500 queried=weak and disappointing
labelled= 4 accuracy=0.500 queried=horrible movie
labelled= 5 accuracy=0.583 queried=waste of time
labelled= 6 accuracy=0.583 queried=hated the acting
labelled= 7 accuracy=0.583 queried=awful dull story
labelled= 8 accuracy=0.583 queried=loved every minute
labelled= 9 accuracy=0.667 queried=excellent film
labelled=10 accuracy=0.750 queried=brilliant and enjoyable
labelled=11 accuracy=0.833 queried=wonderful and delightful
labelled=12 accuracy=0.917 queried=amazing story and acting
```

## 🔍 How it works

1. Train a classifier on a tiny labelled seed set.
2. Score the unlabelled pool by prediction entropy.
3. Label the most uncertain example and repeat, tracking accuracy.

## 🧩 Key concepts

- **Active learning**
- **Uncertainty sampling**
- **Entropy**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add a new class or a few noisy examples and check whether accuracy holds up.

---

<div align="center">

[← Previous](../27_label_propagation/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../29_noisy_channel_speller/README.md)

</div>
