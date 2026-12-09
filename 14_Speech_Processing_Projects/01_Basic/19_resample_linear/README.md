<div align="center">

# Resample with Linear Interpolation

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 19 of 50 - 🌱 Basic**

Change sample rate using simple linear interpolation.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../18_mono_to_stereo/README.md) · [Next ->](../20_change_speed/README.md)

</div>

---

## What it does

Linear interpolation resamples audio to a new rate over the same duration.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/19_resample_linear
python resample_linear.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Original sr/len: 16000 16000
New sr/len: 8000 8000
Original RMS: 0.7071
New RMS: 0.7071
```

## How it works

1. Generate 16 kHz tone.
2. Interpolate to 8 kHz.
3. Compare lengths and RMS.

## Concepts

Resampling | Interpolation | Sample rate

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../18_mono_to_stereo/README.md) · [Next ->](../20_change_speed/README.md)

</div>
