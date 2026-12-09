<div align="center">

# Downmix by Averaging

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 38 of 50 - 🌱 Basic**

Average multiple channels/signals into one.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../37_bit_depth_simulation/README.md) · [Next ->](../39_signal_pad_trim/README.md)

</div>

---

## What it does

Downmixing reduces channels while preserving overall content.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/38_downmix_average
python downmix_average.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Channels: 3
Mix RMS: 0.4082
Mix peak: 0.9169
```

## How it works

1. Create 3 channels.
2. Average.
3. Report RMS.

## Concepts

Downmix | Channels | Average

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../37_bit_depth_simulation/README.md) · [Next ->](../39_signal_pad_trim/README.md)

</div>
