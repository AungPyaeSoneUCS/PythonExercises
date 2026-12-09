<div align="center">

# Mask Phone Numbers

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 33 of 50 · Basic**

Hide the middle digits of phone numbers.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../32_mask_emails/README.md) · [Next →](../34_word_length_histogram/README.md)

</div>

---

## ✨ What it does

Keeping the last few digits makes a number recognisable while hiding sensitive information.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/33_mask_phone_numbers
python mask_phone_numbers.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Original: Call +1 555 123 4567 for support, or ring 09-123-456-789.
Masked  : Call *******4567 for support, or ring *******6789.
```

## 🔍 How it works

1. Find phone-like digit groups.
2. Keep the last four digits and replace the rest with stars.
3. Print the masked text.

## 🧩 Key concepts

- **Privacy masking**
- **Regex callbacks**
- **String formatting**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../32_mask_emails/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../34_word_length_histogram/README.md)

</div>
