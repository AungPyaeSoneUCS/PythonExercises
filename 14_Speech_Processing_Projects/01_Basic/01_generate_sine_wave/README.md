<div align="center">

# Generate a Sine Wave

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 1 of 50 - 🌱 Basic**

Create a pure 440 Hz tone and report its basic properties.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Start of level](../README.md) · [Next ->](../02_generate_square_wave/README.md)

</div>

---

## What it does

A sine wave is the simplest audio signal. This project synthesises one second of a 440 Hz tone at 16 kHz and prints its key statistics.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/01_generate_sine_wave
python generate_sine_wave.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Sample rate: 16000
Duration (s): 1.0
Frequency (Hz): 440.0
Samples: 16000
Peak amplitude: 0.8
RMS: 0.5657
First 8 samples: [0.0, 0.13754, 0.27099, 0.39637, 0.50994, 0.60832, 0.68859, 0.74836]
```

## How it works

1. Set sample rate, duration and frequency.
2. Compute the sine samples with NumPy.
3. Report duration, peak, RMS and first few samples.

## Concepts

Sampling | Sine waves | NumPy arrays

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Start of level](../README.md) · [Next ->](../02_generate_square_wave/README.md)

</div>
