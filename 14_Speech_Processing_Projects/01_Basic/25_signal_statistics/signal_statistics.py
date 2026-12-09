""" Basic 25 - Signal Statistics Report

Print a compact statistical summary of an audio signal.

Run:
    python signal_statistics.py
"""
import numpy as np
SR=16000
rng=np.random.default_rng(3)
t=np.arange(SR)/SR
signal=(0.4*np.sin(2*np.pi*440*t)+0.05*rng.standard_normal(SR)).astype(np.float32)
stats={"samples":len(signal),"min":float(np.min(signal)),"max":float(np.max(signal)),"mean":float(np.mean(signal)),"std":float(np.std(signal)),"rms":float(np.sqrt(np.mean(signal**2))),"peak":float(np.max(np.abs(signal)))}
for k,v in stats.items():
    print(f"{k:>8}: {round(v,6) if isinstance(v,float) else v}")
