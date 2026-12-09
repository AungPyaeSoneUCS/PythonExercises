<div align="center">

# Extract Email Addresses

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 25 of 50 · Basic**

Pull every email address out of a block of text.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../24_collapse_spaces/README.md) · [Next →](../26_extract_urls/README.md)

</div>

---

## ✨ What it does

Email extraction is a classic regex task. A practical pattern allows letters, digits, dots, plus signs and hyphens in the local part.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/25_extract_emails
python extract_emails.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
Emails found: ['ada@example.com', 'help@example.com', 'sales@shop.co.uk', 'support+nlp@company.org']
Count: 4
```

## 🔍 How it works

1. Define a pattern for a local part, the @ sign and a domain.
2. Find every match in the sample text.
3. Print the unique addresses in lowercase.

## 🧩 Key concepts

- **Email regex**
- **findall**
- **Deduplication**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../24_collapse_spaces/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../26_extract_urls/README.md)

</div>
