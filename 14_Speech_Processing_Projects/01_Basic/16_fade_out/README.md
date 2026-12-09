<div align="center">

# Apply a Fade Out

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 16 of 50 - 🌱 Basic**

Gradually ramp the signal down to silence.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../15_fade_in/README.md) · [Next ->](../17_stereo_to_mono/README.md)

</div>

---

## What it does

Fade-out prevents an abrupt ending by multiplying the tail with a descending ramp.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/16_fade_out
python fade_out.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Fade samples: 3200
Start RMS: 0.495
End RMS: 0.0713
Last sample: -0.0
```

## How it works

1. Generate a tone.
2. Apply a linear fade-out ramp.
3. Report start/end RMS.

## Concepts

Fade | Envelope | Editing

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../15_fade_in/README.md) · [Next ->](../17_stereo_to_mono/README.md)

</div>
