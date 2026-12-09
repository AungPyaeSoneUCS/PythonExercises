""" Expert 34 - TTS Expert 04

Generate two synthetic vowel segments at 268 Hz.

Run:
    python tts_expert_04.py
"""
import numpy as np
SR=16000
f0=268; dur=0.25
t=np.arange(int(SR*dur))/SR
env=np.hanning(len(t))
seg=0.7*np.sin(2*np.pi*f0*t)*env
sil=np.zeros(int(SR*0.1))
out=np.concatenate([sil,seg,sil,seg,sil]).astype(np.float32)
print("F0 Hz:", f0)
print("Segment duration s:", dur)
print("Total duration s:", round(len(out)/SR,3))
print("RMS:", round(float(np.sqrt(np.mean(out**2))),5))
