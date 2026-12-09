""" Basic 09 - Clip a Signal

Limit sample values to a safe range.

Run:
    python clip_signal.py
"""
import numpy as np
SR=16000
t=np.arange(SR)/SR
signal=0.9*np.sin(2*np.pi*440*t)
def main():
    clipped=np.clip(signal,-0.5,0.5)
    clipped_count=int(np.sum(np.abs(signal)>0.5))
    print("Original peak:", round(float(np.max(np.abs(signal))),4))
    print("Clipped peak:", round(float(np.max(np.abs(clipped))),4))
    print("Samples clipped:", clipped_count)
    print("Percent clipped:", round(100*clipped_count/len(signal),2))
if __name__ == "__main__":
    main()
