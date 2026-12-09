<div align="center">

# Pad or Trim to Length

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 39 of 50 - 🌱 Basic**

Make a signal exactly a target length.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../38_downmix_average/README.md) · [Next ->](../40_energy_envelope/README.md)

</div>

---

## What it does

Batch ML pipelines require fixed-length audio.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/39_signal_pad_trim
python signal_pad_trim.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Original: 1200
Padded to target: 1600
Trimmed to 800: 800
```

## How it works

1. Create short signal.
2. Pad/trim to target.
3. Report lengths.

## Concepts

Padding | Trim | Batching

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../38_downmix_average/README.md) · [Next ->](../40_energy_envelope/README.md)

</div>
