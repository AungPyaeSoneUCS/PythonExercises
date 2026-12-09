""" Basic 50 - Aliasing Demo

Show how undersampling can misrepresent a high frequency.

Run:
    python aliasing_demo.py
"""
import numpy as np
# original 700 Hz sampled at 8000 Hz appears as 700 Hz (ok)
# but 4700 Hz sampled at 8000 Hz aliases to 3300 Hz
sr=8000
n=np.arange(200)
f_true=4700
sig=np.sin(2*np.pi*f_true*n/sr)
# estimate by zero crossings
zc=int(np.sum(np.abs(np.diff(sig>0))))
apparent=zc/2/(len(n)/sr)
print('Sample rate:', sr)
print('True frequency Hz:', f_true)
print('Apparent frequency Hz (approx):', round(apparent,1))
print('Nyquist Hz:', sr/2)
print('Aliased (apparent != true):', abs(apparent-f_true)>10)
