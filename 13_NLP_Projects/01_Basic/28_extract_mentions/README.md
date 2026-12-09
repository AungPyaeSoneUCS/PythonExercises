<div align="center">

# Extract Mentions

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 28 of 50 · Basic**

Find @mentions in a message and list them uniquely.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../27_extract_hashtags/README.md) · [Next →](../29_extract_numbers/README.md)

</div>

---

## ✨ What it does

Mentions use a similar rule to hashtags but start with @. Removing duplicates is useful when building notification lists.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/28_extract_mentions
python extract_mentions.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Mentions: ['@ada', '@grace', '@linus', '@team_nlp']
Count: 4
```

## 🔍 How it works

1. Match @ followed by letters, digits or underscores.
2. Lowercase each mention.
3. Deduplicate and print the sorted list.

## 🧩 Key concepts

- **Mention regex**
- **Deduplication**
- **Social text**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../27_extract_hashtags/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../29_extract_numbers/README.md)

</div>
