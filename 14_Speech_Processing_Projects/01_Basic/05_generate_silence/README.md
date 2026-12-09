<div align="center">

# Generate Silence

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 5 of 50 - 🌱 Basic**

Create a silent buffer and verify it contains only zeros.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../04_generate_white_noise/README.md) · [Next ->](../06_mix_two_tones/README.md)

</div>

---

## What it does

Silence is the zero signal. It is useful as padding, for alignment, and as a baseline when measuring noise floors.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/05_generate_silence
python generate_silence.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Samples: 8000
Peak: 0.0
RMS: 0.0
All zero: True
```

## How it works

1. Allocate a zero-filled NumPy array.
2. Confirm peak and RMS are zero.
3. Print shape and dtype.

## Concepts

Silence | Zero signal | Baselines

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../04_generate_white_noise/README.md) · [Next ->](../06_mix_two_tones/README.md)

</div>
