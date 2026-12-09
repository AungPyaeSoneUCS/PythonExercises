""" Basic 32 - Mix Three Tones

Blend three sine waves into one chord-like signal.

Run:
    python mix_three_tones.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
sig=(np.sin(2*np.pi*261.6*t)+np.sin(2*np.pi*329.6*t)+np.sin(2*np.pi*392.0*t))/3
print('Frequencies Hz: 261.6, 329.6, 392.0 (C major)')
print('RMS:', round(float(np.sqrt(np.mean(sig**2))),4))
print('Peak:', round(float(np.max(np.abs(sig))),4))
