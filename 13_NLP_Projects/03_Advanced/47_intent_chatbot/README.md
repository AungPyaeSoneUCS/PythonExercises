<div align="center">

# Intent Classification Chatbot

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-standard%20library-6b7280?style=for-the-badge)

**NLP Project 47 of 50 · Advanced**

Classify user messages into intents and reply with templates.

[🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [← Previous](../46_semantic_search/README.md) · [Next →](../48_phrase_translator/README.md)

</div>

---

## ✨ What it does

Many assistants route a message to an intent and then choose a response. This project trains a small classifier and uses it to drive a scripted conversation.

## ▶️ Run it

```powershell
cd 13_NLP_Projects/03_Advanced/47_intent_chatbot
python intent_chatbot.py
```

No packages are required beyond the Python standard library.

## 🖥️ Example output

```text
user: hello
bot : Hello! How can I help you today?  [intent=greet]

user: what is the weather tomorrow
bot : I cannot see outside, but I can help you plan around the forecast.  [intent=weather]

user: what is your name
bot : I am a tiny rule-and-Naive-Bayes chatbot built in pure Python.  [intent=identity]

user: i need help
bot : Ask me about the weather, the time, or just say hello.  [intent=help]

user: tell me the time
bot : You can check the clock on your device for the exact local time.  [intent=time]

user: goodbye
bot : Goodbye, have a great day!  [intent=goodbye]
```

## 🔍 How it works

1. Label example utterances with intents.
2. Train a Naive Bayes classifier over word counts.
3. Classify scripted user messages and print the matching response.

## 🧩 Key concepts

- **Intent classification**
- **Dialogue systems**
- **Response templates**

## 💡 Ideas to try

- Swap the built-in sample text for your own paragraph and compare the result.
- Turn the printed values into a returned dictionary so another project can reuse them.
- Add a new class or a few noisy examples and check whether accuracy holds up.

---

<div align="center">

[← Previous](../46_semantic_search/README.md) · [🏠 NLP Home](../../README.md) · [📚 Advanced index](../README.md) · [Next →](../48_phrase_translator/README.md)

</div>
