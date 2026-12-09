<div align="center">

# Pitch Advanced 05

![Level](https://img.shields.io/badge/Level-Advanced-a855f7?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 15 of 50 - 🚀 Advanced**

Estimate pitch of a 230 Hz voice-like tone.

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../14_pitch_advanced_04/README.md) · [Next ->](../16_pitch_advanced_06/README.md)

</div>

---

## What it does

Estimate pitch of a 230 Hz voice-like tone. This project is fully self-contained and uses synthetic audio with NumPy.

## Run it

```powershell
cd 14_Speech_Processing_Projects/03_Advanced/15_pitch_advanced_05
python pitch_advanced_05.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
True Hz: 230
Estimated Hz: 228.57
Lag samples: 70
```

## How it works

1. Generate a synthetic speech-like signal.
2. Apply the core operation.
3. Print a readable diagnostic report.

## Concepts

Autocorrelation | Pitch | Periodicity

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🚀 Advanced index](../README.md) · [<- Prev](../14_pitch_advanced_04/README.md) · [Next ->](../16_pitch_advanced_06/README.md)

</div>
