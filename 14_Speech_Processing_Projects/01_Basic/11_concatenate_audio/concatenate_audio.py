""" Basic 11 - Concatenate Audio Segments

Join multiple audio clips into one sequence.

Run:
    python concatenate_audio.py
"""
import numpy as np
SR=16000
def tone(freq,dur=0.2):
    t=np.arange(int(SR*dur))/SR
    return 0.5*np.sin(2*np.pi*freq*t)
def main():
    a,b,c=tone(220),tone(330),tone(440)
    joined=np.concatenate([a,b,c]).astype(np.float32)
    print("Segment lengths:", len(a), len(b), len(c))
    print("Total length:", len(joined))
    print("Total seconds:", round(len(joined)/SR,3))
    print("Peak:", round(float(np.max(np.abs(joined))),4))
if __name__ == "__main__":
    main()
