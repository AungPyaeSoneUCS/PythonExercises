<div align="center">

# Keyword Expert 04

![Level](https://img.shields.io/badge/Level-Expert-ef4444?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 44 of 50 - 🧪 Expert**

Spot a keyword with template matching variant 4.

[Speech Home](../../README.md) · [🧪 Expert index](../README.md) · [<- Prev](../43_keyword_expert_03/README.md) · [Next ->](../45_speaker_expert_01/README.md)

</div>

---

## What it does

Spot a keyword with template matching variant 4. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/04_Expert/44_keyword_expert_04
python keyword_expert_04.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Query: [0.23, 0.22, 1500.0]
yes dist= 700.0
no dist= 0.153
Detected: no
```

## How it works

1. Generate a synthetic speech-like signal.
2. Apply the core operation.
3. Print a readable diagnostic report.

## Concepts

Keyword spotting | Templates | Classification

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🧪 Expert index](../README.md) · [<- Prev](../43_keyword_expert_03/README.md) · [Next ->](../45_speaker_expert_01/README.md)

</div>
