<div align="center">

# Add a Simple Echo

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 21 of 50 - 🌱 Basic**

Mix a delayed copy of the signal back into itself.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../20_change_speed/README.md) · [Next ->](../22_add_noise_snr/README.md)

</div>

---

## What it does

An echo is a delayed attenuated copy mixed into the original signal.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/21_add_echo
python add_echo.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Delay samples: 3200
Delay seconds: 0.2
Original peak: 0.7
Echoed peak: 0.7
Nonzero samples: 4776
```

## How it works

1. Create a tone burst.
2. Add delayed copy.
3. Report delay and peak.

## Concepts

Echo | Delay | Effects

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../20_change_speed/README.md) · [Next ->](../22_add_noise_snr/README.md)

</div>
