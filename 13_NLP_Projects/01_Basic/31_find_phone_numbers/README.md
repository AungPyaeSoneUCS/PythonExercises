<div align="center">

# Find Phone Numbers

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 31 of 50 · Basic**

Detect phone numbers written with spaces, dashes or a prefix.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../30_extract_dates/README.md) · [Next →](../32_mask_emails/README.md)

</div>

---

## ✨ What it does

Phone numbers vary by country and separator. A flexible pattern accepts a leading plus sign and several digit groups.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/31_find_phone_numbers
python find_phone_numbers.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
+1 555 123 4567      digits=15551234567
09-123-456-789       digits=09123456789
5551234567           digits=5551234567
Count: 3
```

## 🔍 How it works

1. Match an optional plus sign followed by digit groups.
2. Allow spaces or hyphens between groups.
3. Print normalised digit-only versions alongside the originals.

## 🧩 Key concepts

- **Flexible regex**
- **Digit groups**
- **Normalisation**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../30_extract_dates/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../32_mask_emails/README.md)

</div>
