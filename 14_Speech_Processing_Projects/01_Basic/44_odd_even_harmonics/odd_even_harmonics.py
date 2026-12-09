""" Basic 44 - Odd vs Even Harmonics

Build signals from odd or even harmonics.

Run:
    python odd_even_harmonics.py
"""
import numpy as np
SR=16000; N=4096; t=np.arange(N)/SR; f0=220
odd=sum((1/k)*np.sin(2*np.pi*f0*k*t) for k in [1,3,5,7])
even=sum((1/k)*np.sin(2*np.pi*f0*k*t) for k in [2,4,6,8])
def top_bins(x):
    mag=np.abs(np.fft.rfft(x)); freqs=np.fft.rfftfreq(len(x),1/SR)
    idx=np.argsort(mag)[-4:][::-1]; return [int(round(freqs[i])) for i in idx]
print('Odd harmonic top bins Hz:', top_bins(odd))
print('Even harmonic top bins Hz:', top_bins(even))
