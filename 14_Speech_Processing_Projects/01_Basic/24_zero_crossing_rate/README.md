<div align="center">

# Compute Zero Crossing Rate

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 24 of 50 - 🌱 Basic**

Count how often a waveform crosses zero.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../23_compute_rms_energy/README.md) · [Next ->](../25_signal_statistics/README.md)

</div>

---

## What it does

ZCR correlates with noisiness; noisy signals cross zero more often than low tones.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/24_zero_crossing_rate
python zero_crossing_rate.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Tone ZCR: 0.02494
Noise ZCR: 0.50928
Noise has higher ZCR: True
```

## How it works

1. Generate tone and noise.
2. Compute ZCR.
3. Compare rates.

## Concepts

ZCR | Features | Voicing

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../23_compute_rms_energy/README.md) · [Next ->](../25_signal_statistics/README.md)

</div>
