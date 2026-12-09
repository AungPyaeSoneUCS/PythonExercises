<div align="center">

# Extract URLs

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 26 of 50 · Basic**

Find HTTP and HTTPS links inside free text.

[🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [← Previous](../25_extract_emails/README.md) · [Next →](../27_extract_hashtags/README.md)

</div>

---

## ✨ What it does

Links appear in reviews, messages and scraped pages. This extractor captures the common http and https forms and trims trailing punctuation.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/01_Basic/26_extract_urls
python extract_urls.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
URLs found:
 - http://localhost:8000/demo
 - https://example.com/docs
 - https://nlp.example.org/guide
Count: 3
```

## 🔍 How it works

1. Match http or https followed by non-space characters.
2. Strip trailing punctuation such as commas and full stops.
3. Print the unique URLs.

## 🧩 Key concepts

- **URL regex**
- **findall**
- **Text cleanup**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add another pattern (for example postal codes or IP addresses) to the extractor.

---

<div align="center">

[← Previous](../25_extract_emails/README.md) · [🏠 NLP Home](../../README.md) · [📚 Basic index](../README.md) · [Next →](../27_extract_hashtags/README.md)

</div>
