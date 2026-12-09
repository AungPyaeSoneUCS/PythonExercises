""" Basic 43 - RMS in dBFS

Convert RMS level to dBFS.

Run:
    python rms_dbfs.py
"""
import numpy as np
t=np.arange(16000)/16000
quiet=0.01*np.sin(2*np.pi*440*t)
loud=0.5*np.sin(2*np.pi*440*t)
def dbfs(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
print('Quiet dBFS:', round(dbfs(quiet),2))
print('Loud dBFS:', round(dbfs(loud),2))
print('Difference dB:', round(dbfs(loud)-dbfs(quiet),2))
