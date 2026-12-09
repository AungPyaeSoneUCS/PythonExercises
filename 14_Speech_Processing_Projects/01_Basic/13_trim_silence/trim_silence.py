""" Basic 13 - Trim Leading and Trailing Silence

Remove quiet samples from the start and end of a signal.

Run:
    python trim_silence.py
"""
import numpy as np
SR=16000
t=np.arange(int(SR*0.3))/SR
tone=(0.5*np.sin(2*np.pi*440*t)).astype(np.float32)
signal=np.concatenate([np.zeros(2000), tone, np.zeros(3000)]).astype(np.float32)
def trim(x, threshold=0.01):
    idx=np.where(np.abs(x)>threshold)[0]
    if len(idx)==0: return x[:0]
    return x[idx[0]:idx[-1]+1]
def main():
    trimmed=trim(signal)
    print("Original length:", len(signal))
    print("Trimmed length:", len(trimmed))
    print("Removed samples:", len(signal)-len(trimmed))
    print("Trimmed peak:", round(float(np.max(np.abs(trimmed))),4))
if __name__ == "__main__":
    main()
