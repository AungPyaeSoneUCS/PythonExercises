<div align="center">

# Split Audio into Chunks

![Level](https://img.shields.io/badge/Level-Basic-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Audio](https://img.shields.io/badge/Audio-Synthetic%20%2F%20WAV-0ea5e9?style=for-the-badge)

**Speech Processing Project 14 of 50 - 🌱 Basic**

Divide a long signal into fixed-size chunks.

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../13_trim_silence/README.md) · [Next ->](../15_fade_in/README.md)

</div>

---

## What it does

Chunking is useful for streaming, batching and frame-based processing. The last chunk may be shorter unless padded.

## Run it

```powershell
cd 14_Speech_Processing_Projects/01_Basic/14_split_audio_chunks
python split_audio_chunks.py
```

This project uses **NumPy** (`python -m pip install numpy`); everything else is in the Python standard library.

## Example output

```text
Total samples: 16000
Chunk size: 4000
Chunks: 4
Chunk lengths: [4000, 4000, 4000, 4000]
```

## How it works

1. Generate a one-second signal.
2. Split into 0.25 second chunks.
3. Report chunk count and sizes.

## Concepts

Chunking | Batching | Frames

## Try this next

- Change the sample rate or duration and listen to how the result changes when you save a WAV file.
- Feed a real WAV file into the script instead of the synthetic signal and compare the output.
- Try a different window size or parameter and inspect how the numbers shift.

---

<div align="center">

[Speech Home](../../README.md) · [🌱 Basic index](../README.md) · [<- Prev](../13_trim_silence/README.md) · [Next ->](../15_fade_in/README.md)

</div>
