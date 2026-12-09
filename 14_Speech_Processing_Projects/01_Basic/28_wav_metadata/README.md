<div align="center">

# Inspect WAV Metadata

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 28 of 50 - 🌱 Basic**

Print format metadata from a WAV file.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../27_read_wav_file/README.md) · [Next ->](../29_generate_chirp/README.md)

</div>

---

## What it does

Metadata tells you how to interpret audio bytes.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/28_wav_metadata
python wav_metadata.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Channels: 1
Sample width bytes: 2
Frame rate: 22050
Frames: 22050
Duration s: 1.0
Compression: NONE
```

## How it works

1. Create WAV.
2. Read metadata fields.
3. Print report.

## Concepts

Metadata | WAV | Formats

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../27_read_wav_file/README.md) · [Next ->](../29_generate_chirp/README.md)

</div>
