<div align="center">

# Simple Noise Gate

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 41 of 50 - 🌱 Basic**

Mute samples below a threshold.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../40_energy_envelope/README.md) · [Next ->](../42_peak_detect/README.md)

</div>

---

## What it does

Noise gates suppress quiet background noise.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/41_simple_gate
python simple_gate.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Threshold: 0.05
Muted samples: 8440
Original nonzero: 15960
```

## How it works

1. Create tone with quiet noise tail.
2. Apply threshold gate.
3. Count muted samples.

## Concepts

Gate | Threshold | Noise

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../40_energy_envelope/README.md) · [Next ->](../42_peak_detect/README.md)

</div>
