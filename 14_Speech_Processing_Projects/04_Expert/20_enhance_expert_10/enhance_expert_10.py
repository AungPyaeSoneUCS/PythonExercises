""" Expert 20 - Enhance Expert 10

Denoise a signal with moving-average enhancement variant 10.

Run:
    python enhance_expert_10.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
clean=0.6*np.sin(2*np.pi*440*t)
rng=np.random.default_rng(0)
noisy=clean+0.2*rng.standard_normal(SR)
k=9; kernel=np.ones(k)/k
enh=np.convolve(noisy,kernel,mode='same')
print("Noisy RMS error:", round(float(np.sqrt(np.mean((noisy-clean)**2))),5))
print("Enhanced RMS error:", round(float(np.sqrt(np.mean((enh-clean)**2))),5))
print("Kernel size:", k)
