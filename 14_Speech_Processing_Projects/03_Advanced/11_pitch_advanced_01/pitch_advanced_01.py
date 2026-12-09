""" Advanced 11 - Pitch Advanced 01

Estimate pitch of a 158 Hz voice-like tone.

Run:
    python pitch_advanced_01.py
"""
import numpy as np
SR=16000; F=158
N=2000
t=np.arange(N)/SR
sig=np.sin(2*np.pi*F*t)
sig=sig-np.mean(sig)
corr=np.correlate(sig,sig,mode='full')[N-1:]
corr=corr/(corr[0]+1e-9)
lo,hi=40,400
lag=lo+int(np.argmax(corr[lo:hi]))
print("True Hz:", F)
print("Estimated Hz:", round(SR/lag,2))
print("Lag samples:", lag)
