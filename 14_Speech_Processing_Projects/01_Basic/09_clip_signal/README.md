<div align="center">

# Clip a Signal

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 9 of 50 - 🌱 Basic**

Limit sample values to a safe range.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../08_normalize_audio/README.md) · [Next ->](../10_reverse_audio/README.md)

</div>

---

## What it does

Clipping prevents values from exceeding a threshold but introduces distortion. It is common in digital audio when gain is too high.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/09_clip_signal
python clip_signal.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Original peak: 0.9
Clipped peak: 0.5
Samples clipped: 10000
Percent clipped: 62.5
```

## How it works

1. Generate a loud sine wave.
2. Clip values to [-0.5, 0.5].
3. Count how many samples were clipped.

## Concepts

Clipping | Distortion | Saturation

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../08_normalize_audio/README.md) · [Next ->](../10_reverse_audio/README.md)

</div>
