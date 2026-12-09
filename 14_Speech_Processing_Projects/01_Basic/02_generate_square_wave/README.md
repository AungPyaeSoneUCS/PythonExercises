<div align="center">

# Generate a Square Wave

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 2 of 50 - 🌱 Basic**

Synthesise a square wave and measure its harmonic-rich shape.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../01_generate_sine_wave/README.md) · [Next ->](../03_generate_sawtooth_wave/README.md)

</div>

---

## What it does

Square waves alternate between two levels and contain odd harmonics. This makes them useful for understanding aliasing and timbre.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/02_generate_square_wave
python generate_square_wave.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Frequency (Hz): 220.0
Samples: 8000
Unique levels: [-0.800000011920929, 0.0, 0.800000011920929]
Zero crossings: 220
RMS: 0.8
```

## How it works

1. Create a sine wave at the target frequency.
2. Take the sign to form a square wave.
3. Report duty cycle, peak and zero crossings.

## Concepts

Square waves | Harmonics | Sign function

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../01_generate_sine_wave/README.md) · [Next ->](../03_generate_sawtooth_wave/README.md)

</div>
