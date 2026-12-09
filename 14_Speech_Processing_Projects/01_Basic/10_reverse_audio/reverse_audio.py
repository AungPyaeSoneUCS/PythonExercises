""" Basic 10 - Reverse Audio

Play samples in reverse order.

Run:
    python reverse_audio.py
"""
import numpy as np
SR=16000
t=np.arange(SR//2)/SR
signal=(0.6*np.sin(2*np.pi*(200+400*t)*t)).astype(np.float32)
def main():
    rev=signal[::-1].copy()
    print("Length:", len(signal))
    print("First 5 original:", [round(float(x),4) for x in signal[:5]])
    print("First 5 reversed:", [round(float(x),4) for x in rev[:5]])
    print("Last original == first reversed:", bool(np.isclose(signal[-1], rev[0])))
if __name__ == "__main__":
    main()
