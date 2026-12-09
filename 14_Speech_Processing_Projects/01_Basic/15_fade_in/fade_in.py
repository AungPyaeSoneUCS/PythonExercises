""" Basic 15 - Apply a Fade In

Gradually ramp the signal from silence to full volume.

Run:
    python fade_in.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
signal=(0.7*np.sin(2*np.pi*440*t)).astype(np.float32)
def main():
    out=signal.copy(); n=SR//5
    out[:n]*=np.linspace(0,1,n)
    print("Fade samples:", n)
    print("Start RMS:", round(float(np.sqrt(np.mean(out[:800]**2))),4))
    print("End RMS:", round(float(np.sqrt(np.mean(out[-800:]**2))),4))
    print("Peak:", round(float(np.max(np.abs(out))),4))
if __name__ == "__main__":
    main()
