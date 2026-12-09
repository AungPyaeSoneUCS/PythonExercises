""" Basic 41 - Simple Noise Gate

Mute samples below a threshold.

Run:
    python simple_gate.py
"""
import numpy as np
SR=16000
rng=np.random.default_rng(0)
sig=np.concatenate([0.6*np.sin(2*np.pi*440*np.arange(SR//2)/SR), 0.01*rng.standard_normal(SR//2)])
thr=0.05
gated=np.where(np.abs(sig)>thr, sig, 0.0)
print('Threshold:', thr)
print('Muted samples:', int(np.sum(gated==0)))
print('Original nonzero:', int(np.sum(np.abs(sig)>1e-6)))
