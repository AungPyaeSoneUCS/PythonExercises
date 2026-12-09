""" Basic 46 - Segment Energy Table

Report energy per fixed segment.

Run:
    python audio_segment_energy.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
sig=np.concatenate([0.1*np.sin(2*np.pi*220*t[:4000]), 0.7*np.sin(2*np.pi*220*t[:4000]), 0.02*np.random.default_rng(0).standard_normal(4000), 0.5*np.sin(2*np.pi*220*t[:4000])])
seg=4000
for i in range(0,len(sig),seg):
    s=sig[i:i+seg]; rms=float(np.sqrt(np.mean(s**2)))
    print(f'segment {i//seg}: rms={rms:.4f}')
