""" Basic 04 - Generate White Noise

Create random noise with a flat distribution.

Run:
    python generate_white_noise.py
"""
import numpy as np
SR=16000; DUR=1.0
def main():
    rng=np.random.default_rng(0)
    signal=rng.uniform(-0.5,0.5,int(SR*DUR)).astype(np.float32)
    print("Samples:", len(signal))
    print("Mean:", round(float(signal.mean()),5))
    print("Std:", round(float(signal.std()),5))
    print("Peak:", round(float(np.max(np.abs(signal))),5))
    print("First 5 samples:", [round(float(x),5) for x in signal[:5]])
if __name__ == "__main__":
    main()
