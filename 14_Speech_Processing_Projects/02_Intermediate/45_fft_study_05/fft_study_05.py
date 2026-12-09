""" Intermediate 45 - FFT Study 05

Find the spectral peak of a 650 Hz tone.

Run:
    python fft_study_05.py
"""
import numpy as np
SR=16000; N=4096
t=np.arange(N)/SR
sig=0.7*np.sin(2*np.pi*650*t)
mag=np.abs(np.fft.rfft(sig)); freqs=np.fft.rfftfreq(N,1/SR)
k=int(np.argmax(mag[1:])+1)
print("Peak frequency Hz:", round(float(freqs[k]),2))
print("True frequency Hz:", 650)
print("Peak magnitude:", round(float(mag[k]),2))
