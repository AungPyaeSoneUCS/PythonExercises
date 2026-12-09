""" Basic 36 - Generate a Pulse Train

Create periodic pulses.

Run:
    python pulse_train.py
"""
import numpy as np
SR=16000; N=16000; period=160; width=10
sig=np.zeros(N)
for i in range(N):
    if (i % period) < width: sig[i]=1.0
print('Period samples:', period)
print('Pulse width:', width)
print('Duty cycle:', width/period)
print('Pulses:', int(np.sum(sig==1.0)//width))
