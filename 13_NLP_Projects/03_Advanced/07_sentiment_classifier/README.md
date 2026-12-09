<div align="center">

# Trained Sentiment Classifier

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 07 of 50 · Advanced**

Train a sentiment model and inspect its class probabilities.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../06_spam_detector/README.md) · [Next →](../08_bigram_language_model/README.md)

</div>

---

## ✨ What it does

This project turns a Naive Bayes classifier into a sentiment model that returns calibrated-looking log scores, so you can see how confident each prediction is.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/07_sentiment_classifier
python sentiment_classifier.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Vocabulary size: 25
this is wonderful and fast       -> positive (negative=0.143, positive=0.857)
broken and disappointing         -> negative (negative=0.698, positive=0.302)
love the great quality           -> positive (negative=0.237, positive=0.763)
slow and terrible                -> negative (negative=0.832, positive=0.168)
```

## 🔍 How it works

1. Train on short positive and negative reviews.
2. Convert class log scores into normalised probabilities.
3. Predict new reviews and show the probability of each class.

## 🧩 Key concepts

- **Sentiment analysis**
- **Softmax**
- **Model confidence**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add a new class or a few noisy examples and check whether accuracy holds up.

---

<div align="center">

[← Previous](../06_spam_detector/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../08_bigram_language_model/README.md)

</div>
