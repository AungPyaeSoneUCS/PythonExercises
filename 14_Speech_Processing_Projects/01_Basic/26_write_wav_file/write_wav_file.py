""" Basic 26 - Write a WAV File

Save a generated tone to a WAV file using the stdlib wave module.

Run:
    python write_wav_file.py
"""
import wave, os, numpy as np
SR=16000
t=np.arange(SR)/SR
signal=(0.7*np.sin(2*np.pi*440*t))
pcm=(np.clip(signal,-1,1)*32767).astype(np.int16)
name='tone_440.wav'
with wave.open(name,'wb') as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(pcm.tobytes())
print("Wrote:", name)
print("File size bytes:", os.path.getsize(name))
print("Duration seconds:", len(pcm)/SR)
os.remove(name)
print("Cleaned up temp file: yes")
