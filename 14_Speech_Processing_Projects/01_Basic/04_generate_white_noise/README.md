<div align="center">

# Generate White Noise

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 4 of 50 - 🌱 Basic**

Create random noise with a flat distribution.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../03_generate_sawtooth_wave/README.md) · [Next ->](../05_generate_silence/README.md)

</div>

---

## What it does

White noise has roughly equal energy across frequencies. It is useful for testing, masking and measuring systems.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/04_generate_white_noise
python generate_white_noise.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Samples: 16000
Mean: 0.00185
Std: 0.28846
Peak: 0.5
First 5 samples: [0.13696, -0.23021, -0.45903, -0.48347, 0.31327]
```

## How it works

1. Sample random values from a uniform distribution.
2. Scale to a safe amplitude.
3. Report mean, standard deviation and peak.

## Concepts

White noise | Random signals | Statistics

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../03_generate_sawtooth_wave/README.md) · [Next ->](../05_generate_silence/README.md)

</div>
