<div align="center">

# Int16 PCM Roundtrip

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 45 of 50 - 🌱 Basic**

Convert float audio to int16 and back.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../44_odd_even_harmonics/README.md) · [Next ->](../46_audio_segment_energy/README.md)

</div>

---

## What it does

This is the core of WAV PCM storage.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/45_int16_pcm_roundtrip
python int16_pcm_roundtrip.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Max roundtrip error: 3e-05
SNR dB approx: 88.69
```

## How it works

1. Generate float signal.
2. Convert to int16 and back.
3. Measure roundtrip error.

## Concepts

PCM | int16 | Quantization

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../44_odd_even_harmonics/README.md) · [Next ->](../46_audio_segment_energy/README.md)

</div>
