""" Basic 40 - Energy Envelope

Compute a smoothed energy envelope.

Run:
    python energy_envelope.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
sig=np.sin(2*np.pi*220*t)*(0.5+0.5*np.sin(2*np.pi*2*t))
env=np.abs(sig)
k=401; kernel=np.ones(k)/k
smooth=np.convolve(env,kernel,mode='same')
print('Envelope min/max:', round(float(smooth.min()),4), round(float(smooth.max()),4))
print('Envelope mean:', round(float(smooth.mean()),4))
