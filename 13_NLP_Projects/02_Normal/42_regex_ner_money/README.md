<div align="center">

# Extract Money Amounts

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 42 of 50 · Normal**

Parse currency symbols, thousands separators and codes.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../41_regex_ner_dates/README.md) · [Next →](../43_sentence_similarity/README.md)

</div>

---

## ✨ What it does

Money extraction combines regex with numeric cleanup. Supporting both prefix symbols and suffix codes makes the parser more realistic.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/42_regex_ner_money
python regex_ner_money.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
USD 1,249.99
USD 25.00
EUR 12.50
GBP 99.00
USD 5.00
Total USD: 1279.99
```

## 🔍 How it works

1. Match optional currency symbols or codes around a number.
2. Remove thousands separators and convert to float.
3. Print the amount, currency and normalised value.

## 🧩 Key concepts

- **Currency parsing**
- **Regex groups**
- **Numeric cleanup**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../41_regex_ner_dates/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../43_sentence_similarity/README.md)

</div>
