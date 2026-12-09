""" Basic 12 - Repeat an Audio Clip

Loop a short clip several times.

Run:
    python repeat_audio.py
"""
import numpy as np
SR=16000
t=np.arange(int(SR*0.2))/SR
clip=(0.4*np.sin(2*np.pi*440*t)).astype(np.float32)
def main():
    looped=np.tile(clip,4)
    print("Clip length:", len(clip))
    print("Repeats:", 4)
    print("Looped length:", len(looped))
    print("Seconds:", round(len(looped)/SR,3))
    print("Matches expected:", len(looped)==len(clip)*4)
if __name__ == "__main__":
    main()
