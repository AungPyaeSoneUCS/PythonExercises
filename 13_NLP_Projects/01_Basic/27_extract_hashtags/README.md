<div align="center">

# Extract Hashtags

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 27 of 50 · Basic**

Collect hashtags from a social media style post.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../26_extract_urls/README.md) · [Next →](../28_extract_mentions/README.md)

</div>

---

## ✨ What it does

Hashtags are a simple, well-defined pattern: a hash followed by letters, digits or underscores. They are ideal for practising boundary handling.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/27_extract_hashtags
python extract_hashtags.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Hashtags: {'nlp': 2, 'machinelearning': 1, 'python': 1, 'project': 1}
Unique: 4  Total: 5
```

## 🔍 How it works

1. Match a # followed by one or more word characters.
2. Normalise the results to lowercase.
3. Count how often each tag appears.

## 🧩 Key concepts

- **Hashtag regex**
- **Social text**
- **Counter**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../26_extract_urls/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../28_extract_mentions/README.md)

</div>
