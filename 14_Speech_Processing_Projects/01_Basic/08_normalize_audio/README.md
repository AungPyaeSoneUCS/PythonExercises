<div align="center">

# Normalize Audio

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 8 of 50 - 🌱 Basic**

Scale audio so its peak reaches a target level.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../07_amplitude_scale/README.md) · [Next ->](../09_clip_signal/README.md)

</div>

---

## What it does

Normalization makes recordings comparable. Peak normalization divides by the maximum absolute sample.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/08_normalize_audio
python normalize_audio.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Original peak: 0.1
Normalized peak: 0.99
Target: 0.99
RMS before/after: 0.0578 0.5724
```

## How it works

1. Generate a quiet random signal.
2. Compute the current peak.
3. Scale to a target peak of 0.99.

## Concepts

Normalization | Peak | Dynamic range

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../07_amplitude_scale/README.md) · [Next ->](../09_clip_signal/README.md)

</div>
