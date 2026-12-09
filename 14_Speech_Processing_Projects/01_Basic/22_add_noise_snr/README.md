<div align="center">

# Add Noise at Target SNR

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 22 of 50 - 🌱 Basic**

Mix Gaussian noise into a clean tone at a chosen SNR.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../21_add_echo/README.md) · [Next ->](../23_compute_rms_energy/README.md)

</div>

---

## What it does

Noise mixing is used for augmentation and robustness testing.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/22_add_noise_snr
python add_noise_snr.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Target SNR dB: 10
Actual SNR dB: 10.0
Clean RMS: 0.4243
Noisy RMS: 0.4448
```

## How it works

1. Generate clean tone.
2. Create scaled Gaussian noise.
3. Report target/actual SNR.

## Concepts

Noise | SNR | Augmentation

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../21_add_echo/README.md) · [Next ->](../23_compute_rms_energy/README.md)

</div>
