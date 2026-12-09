<div align="center">

# Generate a Ramp Signal

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 35 of 50 - 🌱 Basic**

Create a linearly increasing signal.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../34_invert_polarity/README.md) · [Next ->](../36_pulse_train/README.md)

</div>

---

## What it does

Ramps are useful for tests and simple envelopes.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/35_ramp_signal
python ramp_signal.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Length: 16000
Min/Max: -1.0 1.0
Mean: 0.0
First/last: -1.0 1.0
```

## How it works

1. Create linear ramp.
2. Report min/max/mean.

## Concepts

Ramp | Envelope | Basics

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../34_invert_polarity/README.md) · [Next ->](../36_pulse_train/README.md)

</div>
