""" Expert 33 - TTS Expert 03

Generate two synthetic vowel segments at 246 Hz.

Run:
    python tts_expert_03.py
"""
import numpy as np
SR=16000
f0=246; dur=0.25
t=np.arange(int(SR*dur))/SR
env=np.hanning(len(t))
seg=0.7*np.sin(2*np.pi*f0*t)*env
sil=np.zeros(int(SR*0.1))
out=np.concatenate([sil,seg,sil,seg,sil]).astype(np.float32)
print("F0 Hz:", f0)
print("Segment duration s:", dur)
print("Total duration s:", round(len(out)/SR,3))
print("RMS:", round(float(np.sqrt(np.mean(out**2))),5))
