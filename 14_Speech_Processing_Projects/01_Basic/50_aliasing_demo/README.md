<div align="center">

# Aliasing Demo

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 50 of 50 - 🌱 Basic**

Show how undersampling can misrepresent a high frequency.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../49_normalize_rms/README.md) · [End of level ->](../README.md)

</div>

---

## What it does

Aliasing happens when sampling rate is too low for signal frequency.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/50_aliasing_demo
python aliasing_demo.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Sample rate: 8000
True frequency Hz: 4700
Apparent frequency Hz (approx): 3280.0
Nyquist Hz: 4000.0
Aliased (apparent != true): True
```

## How it works

1. Create a high-frequency tone.
2. Sample at too-low rate.
3. Compare apparent frequency.

## Concepts

Aliasing | Sampling | Nyquist

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../49_normalize_rms/README.md) · [End of level ->](../README.md)

</div>
