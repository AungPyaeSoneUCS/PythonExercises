""" Intermediate 29 - Filter Study 01

Apply a low-pass FIR filter with 600 Hz cutoff.

Run:
    python filter_study_01.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
sig=(np.sin(2*np.pi*300*t)+0.5*np.sin(2*np.pi*3000*t)).astype(np.float32)
N=101; n=np.arange(N)-N//2
h=np.sinc(2*600/SR*n)*np.hamming(N); h/=h.sum()
out=np.convolve(sig,h,mode='same')
print("Cutoff Hz:", 600)
print("Kernel length:", N)
print("Input RMS:", round(float(np.sqrt(np.mean(sig**2))),4))
print("Output RMS:", round(float(np.sqrt(np.mean(out**2))),4))
