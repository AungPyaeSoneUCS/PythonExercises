<div align="center">

# Mix Three Tones

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 32 of 50 - 🌱 Basic**

Blend three sine waves into one chord-like signal.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../31_delay_signal/README.md) · [Next ->](../33_rectify_signal/README.md)

</div>

---

## What it does

Mixing multiple tones demonstrates additive synthesis.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/32_mix_three_tones
python mix_three_tones.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Frequencies Hz: 261.6, 329.6, 392.0 (C major)
RMS: 0.4085
Peak: 0.9987
```

## How it works

1. Generate 3 tones.
2. Average them.
3. Report RMS.

## Concepts

Mixing | Additive | Synthesis

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../31_delay_signal/README.md) · [Next ->](../33_rectify_signal/README.md)

</div>
