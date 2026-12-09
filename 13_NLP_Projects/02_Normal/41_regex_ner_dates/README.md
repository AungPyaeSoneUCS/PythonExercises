<div align="center">

# Extract and Normalise Dates

![Level](https://img.shields.io/badge/Level-Normal-3b82f6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 41 of 50 · Normal**

Convert several date formats into ISO YYYY-MM-DD.

[🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [← Previous](../40_named_entity_rules/README.md) · [Next →](../42_regex_ner_money/README.md)

</div>

---

## ✨ What it does

Normalising dates makes them sortable and comparable. This project combines regex capture groups with a month lookup.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/02_Normal/41_regex_ner_dates
python regex_ner_dates.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
2026-04-12           -> 2026-04-12
2025-12-01           -> 2025-12-01
05/06/2026           -> 2026-06-05
July 18, 2026        -> 2026-07-18
```

## 🔍 How it works

1. Match ISO, numeric and named-month date formats.
2. Convert each match through datetime.strptime.
3. Print the original and ISO forms.

## 🧩 Key concepts

- **Date parsing**
- **Capture groups**
- **Normalisation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../40_named_entity_rules/README.md) · [🏠 NLP Home](../../README.md) · [📚 Normal index](../README.md) · [Next →](../42_regex_ner_money/README.md)

</div>
