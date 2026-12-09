""" Basic 16 - Apply a Fade Out

Gradually ramp the signal down to silence.

Run:
    python fade_out.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
signal=(0.7*np.sin(2*np.pi*440*t)).astype(np.float32)
out=signal.copy(); n=SR//5
out[-n:]*=np.linspace(1,0,n)
print("Fade samples:", n)
print("Start RMS:", round(float(np.sqrt(np.mean(out[:800]**2))),4))
print("End RMS:", round(float(np.sqrt(np.mean(out[-800:]**2))),4))
print("Last sample:", round(float(out[-1]),6))
