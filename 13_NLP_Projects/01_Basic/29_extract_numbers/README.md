<div align="center">

# Extract Numbers

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 29 of 50 · Basic**

Find integers and decimals in a paragraph.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../28_extract_mentions/README.md) · [Next →](../30_extract_dates/README.md)

</div>

---

## ✨ What it does

Numeric extraction is useful for parsing prices, measurements and statistics from prose. The pattern accepts an optional decimal part.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/29_extract_numbers
python extract_numbers.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Raw strings: ['92.5', '12', '3', '0.001']
Numbers   : [92.5, 12.0, 3.0, 0.001]
Sum       : 107.501
```

## 🔍 How it works

1. Match one or more digits with an optional decimal point.
2. Convert matches to floats where appropriate.
3. Print both the raw strings and numeric values.

## 🧩 Key concepts

- **Number regex**
- **Type conversion**
- **Parsing**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../28_extract_mentions/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../30_extract_dates/README.md)

</div>
