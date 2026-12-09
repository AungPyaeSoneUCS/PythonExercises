""" Intermediate 26 - Window Study 06

Apply a blackman window to a speech frame.

Run:
    python window_study_06.py
"""
import numpy as np
N=350
win=np.blackman(N).astype(np.float32)
frame=np.ones(N,dtype=np.float32)
out=frame*win
print("Window length:", N)
print("Min/Max:", round(float(win.min()),6), round(float(win.max()),4))
print("Edge values:", round(float(win[0]),6), round(float(win[-1]),6))
print("Energy ratio:", round(float(np.sum(out**2)/np.sum(frame**2)),4))
