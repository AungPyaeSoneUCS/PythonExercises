<div align="center">

# Mask Email Addresses

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 32 of 50 · Basic**

Redact email addresses before sharing text.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../31_find_phone_numbers/README.md) · [Next →](../33_mask_phone_numbers/README.md)

</div>

---

## ✨ What it does

Redaction protects personal data. This project replaces the local part with stars while keeping enough context for the text to remain readable.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/32_mask_emails
python mask_emails.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Original: Please email ada@example.com or support@company.org. The newsletter comes from news@updates.io every Friday.
Masked  : Please email ***@example.com or *******@company.org. The newsletter comes from ****@updates.io every Friday.
```

## 🔍 How it works

1. Find each email address with a regex.
2. Replace it using a callback that preserves the domain.
3. Print the redacted paragraph.

## 🧩 Key concepts

- **Data redaction**
- **Regex callbacks**
- **Privacy**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../31_find_phone_numbers/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../33_mask_phone_numbers/README.md)

</div>
