<div align="center">

# Rectify a Signal

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 33 of 50 - 🌱 Basic**

Take absolute value of waveform samples.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../32_mix_three_tones/README.md) · [Next ->](../34_invert_polarity/README.md)

</div>

---

## What it does

Full-wave rectification is used in envelope detection.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/33_rectify_signal
python rectify_signal.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Mean before: 0.0
Mean after rectification: 0.6366
Peak after: 1.0
```

## How it works

1. Generate sine.
2. Apply abs().
3. Compare mean before/after.

## Concepts

Rectification | Envelope | Abs

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../32_mix_three_tones/README.md) · [Next ->](../34_invert_polarity/README.md)

</div>
