""" Basic 31 - Delay a Signal

Shift a signal in time by padding zeros.

Run:
    python delay_signal.py
"""
import numpy as np
SR=16000
t=np.arange(int(SR*0.3))/SR
tone=0.6*np.sin(2*np.pi*440*t)
delay=int(0.1*SR)
out=np.concatenate([np.zeros(delay), tone])
print('Delay samples:', delay)
print('Delay ms:', round(delay/SR*1000,1))
print('Original length:', len(tone))
print('Delayed length:', len(out))
