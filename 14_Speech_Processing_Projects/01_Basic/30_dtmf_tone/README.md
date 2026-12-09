<div align="center">

# Generate a DTMF Tone

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 30 of 50 - 🌱 Basic**

Create a dual-tone like a phone keypad button.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../29_generate_chirp/README.md) · [Next ->](../31_delay_signal/README.md)

</div>

---

## What it does

DTMF combines two specific frequencies; this synthesizes key '5'.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/30_dtmf_tone
python dtmf_tone.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Key: 5
Frequencies: 770 1336
Duration: 0.5
Peak: 0.7996
RMS: 0.4
```

## How it works

1. Pick DTMF pair.
2. Sum two sines.
3. Report frequencies and peak.

## Concepts

DTMF | Dual tone | Telephony

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../29_generate_chirp/README.md) · [Next ->](../31_delay_signal/README.md)

</div>
