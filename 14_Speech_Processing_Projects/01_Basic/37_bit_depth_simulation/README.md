<div align="center">

# Simulate Bit Depths

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 37 of 50 - 🌱 Basic**

Compare 16-bit and 4-bit quantization.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../36_pulse_train/README.md) · [Next ->](../38_downmix_average/README.md)

</div>

---

## What it does

Lower bit depth increases quantization noise audibly.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/37_bit_depth_simulation
python bit_depth_simulation.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
16-bit error RMS: 9.1e-06
4-bit error RMS: 0.04123
4-bit levels: 16
```

## How it works

1. Generate sine.
2. Quantize at 16 and 4 bits.
3. Compare errors.

## Concepts

Bit depth | Quantization | Noise

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../36_pulse_train/README.md) · [Next ->](../38_downmix_average/README.md)

</div>
