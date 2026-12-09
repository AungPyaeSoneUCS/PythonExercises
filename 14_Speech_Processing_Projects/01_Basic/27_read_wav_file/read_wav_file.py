""" Basic 27 - Read a WAV File

Write then read a WAV file and verify the samples round-trip.

Run:
    python read_wav_file.py
"""
import wave, os, numpy as np
SR=16000
t=np.arange(SR//2)/SR
orig=(0.5*np.sin(2*np.pi*330*t))
name='temp_read.wav'
pcm=(orig*32767).astype(np.int16)
with wave.open(name,'wb') as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(pcm.tobytes())
with wave.open(name,'rb') as wf:
    n=wf.getnframes(); sr=wf.getframerate(); ch=wf.getnchannels()
    data=np.frombuffer(wf.readframes(n), dtype=np.int16)
os.remove(name)
restored=data.astype(np.float32)/32767
print("Channels:", ch)
print("Sample rate:", sr)
print("Frames:", n)
print("Peak original:", round(float(np.max(np.abs(orig))),4))
print("Peak restored:", round(float(np.max(np.abs(restored))),4))
