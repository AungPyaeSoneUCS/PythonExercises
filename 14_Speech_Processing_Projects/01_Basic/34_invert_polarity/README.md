<div align="center">

# Invert Polarity

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 34 of 50 - 🌱 Basic**

Flip the sign of every sample.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../33_rectify_signal/README.md) · [Next ->](../35_ramp_signal/README.md)

</div>

---

## What it does

Polarity inversion sounds identical alone but matters when mixing.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/34_invert_polarity
python invert_polarity.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
First sample: 0.12035
Inverted first sample: -0.12035
Sum is zero: True
```

## How it works

1. Generate tone.
2. Multiply by -1.
3. Verify inversion.

## Concepts

Polarity | Phase | Mixing

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../33_rectify_signal/README.md) · [Next ->](../35_ramp_signal/README.md)

</div>
