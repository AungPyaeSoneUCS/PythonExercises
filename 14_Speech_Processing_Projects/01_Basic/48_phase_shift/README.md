<div align="center">

# Phase Shift a Sine

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 48 of 50 - 🌱 Basic**

Shift a sine wave by a phase offset.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../47_tone_and_silence_pattern/README.md) · [Next ->](../49_normalize_rms/README.md)

</div>

---

## What it does

Phase matters when combining signals; two tones can cancel.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/48_phase_shift
python phase_shift.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Max abs original: 1.0
Max abs phase-shifted: 1.0
Max abs sum (cancellation): 0.0
```

## How it works

1. Generate sine and phase-shifted sine.
2. Compare samples.
3. Show cancellation.

## Concepts

Phase | Sine | Interference

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../47_tone_and_silence_pattern/README.md) · [Next ->](../49_normalize_rms/README.md)

</div>
