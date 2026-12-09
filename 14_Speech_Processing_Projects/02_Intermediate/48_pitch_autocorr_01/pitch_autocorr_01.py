""" Intermediate 48 - Autocorrelation Pitch

Estimate pitch from autocorrelation peaks.

Run:
    python pitch_autocorr_01.py
"""
import numpy as np
SR=16000; F=180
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
