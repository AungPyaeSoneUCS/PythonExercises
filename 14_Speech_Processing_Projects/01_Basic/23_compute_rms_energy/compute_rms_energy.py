""" Basic 23 - Compute RMS Energy

Measure the average energy of an audio signal.

Run:
    python compute_rms_energy.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
tone=0.5*np.sin(2*np.pi*440*t)
rng=np.random.default_rng(0)
noise=0.1*rng.standard_normal(SR)
def rms(x): return float(np.sqrt(np.mean(x**2)))
print("Tone RMS:", round(rms(tone),5))
print("Noise RMS:", round(rms(noise),5))
print("Tone louder than noise:", rms(tone)>rms(noise))
print("Tone peak:", round(float(np.max(np.abs(tone))),4))
