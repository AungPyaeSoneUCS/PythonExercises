<div align="center">

# Extract Dates

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 30 of 50 · Basic**

Recognise several common date formats in text.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../29_extract_numbers/README.md) · [Next →](../31_find_phone_numbers/README.md)

</div>

---

## ✨ What it does

Dates arrive in many shapes. This extractor covers ISO dates, day/month/year dates and month-name dates, then shows what it found.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/30_extract_dates
python extract_dates.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
2026-03-14             ISO
15/03/2026             day/month/year
March 10, 2026         named month
2025-11-02             ISO
Count: 4
```

## 🔍 How it works

1. Write alternatives for ISO, numeric and named-month formats.
2. Find every match in the sample text.
3. Print each match with its detected style.

## 🧩 Key concepts

- **Alternation**
- **Date formats**
- **Pattern matching**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../29_extract_numbers/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../31_find_phone_numbers/README.md)

</div>
