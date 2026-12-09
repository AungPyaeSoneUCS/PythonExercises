""" Advanced 49 - Spectral Subtraction 01

Reduce noise with spectral subtraction variant 1.

Run:
    python specsub_advanced_01.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
clean=0.6*np.sin(2*np.pi*440*t)
rng=np.random.default_rng(0)
noise=0.15*rng.standard_normal(SR)
sig=clean+noise
n_fft=512; hop=256; win=np.hanning(n_fft)
frames=np.array([sig[i:i+n_fft]*win for i in range(0,len(sig)-n_fft,hop)])
mag=np.abs(np.fft.rfft(frames,axis=1))
noise_mag=np.mean(mag[:10],axis=0,keepdims=True)
clean_mag=np.maximum(mag-noise_mag,0)
print("Frames:", len(frames))
print("Noise floor mean:", round(float(np.mean(noise_mag)),4))
print("Enhanced spectrogram max:", round(float(np.max(clean_mag)),2))
