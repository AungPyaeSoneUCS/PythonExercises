""" Basic 21 - Add a Simple Echo

Mix a delayed copy of the signal back into itself.

Run:
    python add_echo.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
signal=np.zeros(SR, dtype=np.float32)
burst=int(0.15*SR)
signal[:burst]=0.7*np.sin(2*np.pi*440*t[:burst])
delay=int(0.2*SR)
out=signal.copy(); out[delay:]+=0.4*signal[:len(signal)-delay]
out=np.clip(out,-1,1)
print("Delay samples:", delay)
print("Delay seconds:", round(delay/SR,3))
print("Original peak:", round(float(np.max(np.abs(signal))),4))
print("Echoed peak:", round(float(np.max(np.abs(out))),4))
print("Nonzero samples:", int(np.sum(np.abs(out)>0.001)))
