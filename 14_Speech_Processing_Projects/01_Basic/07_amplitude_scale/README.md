<div align="center">

# Scale Amplitude

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 7 of 50 - 🌱 Basic**

Change signal loudness by multiplying samples.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../06_mix_two_tones/README.md) · [Next ->](../08_normalize_audio/README.md)

</div>

---

## What it does

Amplitude scaling is the simplest gain operation. Doubling amplitude makes a signal louder but can also cause clipping.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/07_amplitude_scale
python amplitude_scale.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Original peak: 0.2
Gained peak: 0.5
Original RMS: 0.1414
Gained RMS: 0.3536
Gain factor: 2.5
```

## How it works

1. Generate a sine wave.
2. Multiply by a gain factor.
3. Compare peak and RMS before and after.

## Concepts

Gain | Amplitude | Clipping risk

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../06_mix_two_tones/README.md) · [Next ->](../08_normalize_audio/README.md)

</div>
