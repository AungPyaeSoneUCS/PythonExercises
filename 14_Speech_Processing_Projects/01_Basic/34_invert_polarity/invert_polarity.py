""" Basic 34 - Invert Polarity

Flip the sign of every sample.

Run:
    python invert_polarity.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
sig=0.7*np.sin(2*np.pi*440*t)
inv=-sig
print('First sample:', round(float(sig[1]),5))
print('Inverted first sample:', round(float(inv[1]),5))
print('Sum is zero:', bool(np.allclose(sig+inv,0)))
