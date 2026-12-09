<div align="center">

# Vocoder Expert 03

![Level](https://img.shields.io/badge/Level-Expert-ef4444?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 23 of 50 - 🧪 Expert**

Synthesize voiced speech with 160 Hz pitch.

[Speech Home](../../README.md) · [🧪 Expert index](../README.md) · [<- Prev](../22_vocoder_expert_02/README.md) · [Next ->](../24_vocoder_expert_04/README.md)

</div>

---

## What it does

Synthesize voiced speech with 160 Hz pitch. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/04_Expert/23_vocoder_expert_03
python vocoder_expert_03.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
F0 Hz: 160
Period samples: 100
Output RMS: 0.21861
```

## How it works

1. Generate a synthetic speech-like signal.
2. Apply the core operation.
3. Print a readable diagnostic report.

## Concepts

Vocoder | Excitation | Resonance

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🧪 Expert index](../README.md) · [<- Prev](../22_vocoder_expert_02/README.md) · [Next ->](../24_vocoder_expert_04/README.md)

</div>
