""" Basic 48 - Phase Shift a Sine

Shift a sine wave by a phase offset.

Run:
    python phase_shift.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
a=np.sin(2*np.pi*440*t)
b=np.sin(2*np.pi*440*t + np.pi)
s=a+b
print('Max abs original:', round(float(np.max(np.abs(a))),4))
print('Max abs phase-shifted:', round(float(np.max(np.abs(b))),4))
print('Max abs sum (cancellation):', round(float(np.max(np.abs(s))),8))
