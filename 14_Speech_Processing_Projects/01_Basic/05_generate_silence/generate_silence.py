""" Basic 05 - Generate Silence

Create a silent buffer and verify it contains only zeros.

Run:
    python generate_silence.py
"""
import numpy as np
SR=16000; DUR=0.5
def main():
    signal=np.zeros(int(SR*DUR), dtype=np.float32)
    print("Samples:", len(signal))
    print("Peak:", float(np.max(np.abs(signal))))
    print("RMS:", float(np.sqrt(np.mean(signal**2))))
    print("All zero:", bool(np.all(signal==0)))
if __name__ == "__main__":
    main()
