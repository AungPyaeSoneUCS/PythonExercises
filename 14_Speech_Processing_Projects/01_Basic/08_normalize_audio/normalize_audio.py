""" Basic 08 - Normalize Audio

Scale audio so its peak reaches a target level.

Run:
    python normalize_audio.py
"""
import numpy as np
rng=np.random.default_rng(1)
signal=rng.uniform(-0.1,0.1,16000).astype(np.float32)
def normalize(x, target=0.99):
    peak=float(np.max(np.abs(x))) or 1.0
    return (x/peak*target).astype(np.float32)
def main():
    out=normalize(signal)
    print("Original peak:", round(float(np.max(np.abs(signal))),4))
    print("Normalized peak:", round(float(np.max(np.abs(out))),4))
    print("Target:", 0.99)
    print("RMS before/after:", round(float(np.sqrt(np.mean(signal**2))),4), round(float(np.sqrt(np.mean(out**2))),4))
if __name__ == "__main__":
    main()
