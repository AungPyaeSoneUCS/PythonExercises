""" Basic 28 - Inspect WAV Metadata

Print format metadata from a WAV file.

Run:
    python wav_metadata.py
"""
import wave, os, numpy as np
SR=22050
data=(np.sin(2*np.pi*440*np.arange(SR)/SR)*0.4*32767).astype(np.int16)
name='meta.wav'
with wave.open(name,'wb') as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(data.tobytes())
with wave.open(name,'rb') as wf:
    print("Channels:", wf.getnchannels())
    print("Sample width bytes:", wf.getsampwidth())
    print("Frame rate:", wf.getframerate())
    print("Frames:", wf.getnframes())
    print("Duration s:", round(wf.getnframes()/wf.getframerate(),3))
    print("Compression:", wf.getcomptype())
os.remove(name)
