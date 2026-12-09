<div align="center">

# Generate a Sawtooth Wave

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 3 of 50 - 🌱 Basic**

Build a sawtooth waveform from a phase ramp.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../02_generate_square_wave/README.md) · [Next ->](../04_generate_white_noise/README.md)

</div>

---

## What it does

A sawtooth ramps linearly then resets. It contains both even and odd harmonics and is common in synthesizers.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/03_generate_sawtooth_wave
python generate_sawtooth_wave.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Frequency (Hz): 220.0
Min/Max: -0.8 0.798
Mean: -0.001
First 10 samples: [-0.8, -0.778, -0.756, -0.734, -0.712, -0.69, -0.668, -0.646, -0.624, -0.602]
```

## How it works

1. Create a phase ramp using modulo arithmetic.
2. Scale it to the -1..1 range.
3. Print min, max and a short sample preview.

## Concepts

Sawtooth waves | Phase | Harmonics

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../02_generate_square_wave/README.md) · [Next ->](../04_generate_white_noise/README.md)

</div>
