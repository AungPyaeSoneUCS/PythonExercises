<div align="center">

# Compute RMS Energy

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 23 of 50 - 🌱 Basic**

Measure the average energy of an audio signal.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../22_add_noise_snr/README.md) · [Next ->](../24_zero_crossing_rate/README.md)

</div>

---

## What it does

RMS is a standard loudness proxy used in VAD and normalization.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/23_compute_rms_energy
python compute_rms_energy.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Tone RMS: 0.35355
Noise RMS: 0.09973
Tone louder than noise: True
Tone peak: 0.5
```

## How it works

1. Generate tone and noise.
2. Compute RMS for each.
3. Compare values.

## Concepts

RMS | Energy | Loudness

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../22_add_noise_snr/README.md) · [Next ->](../24_zero_crossing_rate/README.md)

</div>
