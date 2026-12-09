<div align="center">

# Segment Energy Table

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 46 of 50 - 🌱 Basic**

Report energy per fixed segment.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../45_int16_pcm_roundtrip/README.md) · [Next ->](../47_tone_and_silence_pattern/README.md)

</div>

---

## What it does

Segment energy helps find loud/quiet parts.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/46_audio_segment_energy
python audio_segment_energy.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
segment 0: rms=0.0707
segment 1: rms=0.4950
segment 2: rms=0.0200
segment 3: rms=0.3536
```

## How it works

1. Split signal into segments.
2. Compute RMS per segment.
3. Print table.

## Concepts

Segmentation | Energy | Reporting

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../45_int16_pcm_roundtrip/README.md) · [Next ->](../47_tone_and_silence_pattern/README.md)

</div>
