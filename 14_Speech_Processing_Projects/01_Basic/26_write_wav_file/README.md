<div align="center">

# Write a WAV File

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 26 of 50 - 🌱 Basic**

Save a generated tone to a WAV file using the stdlib wave module.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../25_signal_statistics/README.md) · [Next ->](../27_read_wav_file/README.md)

</div>

---

## What it does

The stdlib wave module writes PCM WAV files without external dependencies.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/26_write_wav_file
python write_wav_file.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Wrote: tone_440.wav
File size bytes: 32044
Duration seconds: 1.0
Cleaned up temp file: yes
```

## How it works

1. Generate tone.
2. Convert to int16 PCM.
3. Write file and report size.

## Concepts

WAV | wave module | PCM

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../25_signal_statistics/README.md) · [Next ->](../27_read_wav_file/README.md)

</div>
