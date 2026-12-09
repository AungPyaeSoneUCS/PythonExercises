""" Basic 14 - Split Audio into Chunks

Divide a long signal into fixed-size chunks.

Run:
    python split_audio_chunks.py
"""
import numpy as np
SR=16000
signal=np.sin(2*np.pi*440*np.arange(SR)/SR).astype(np.float32)
def chunk(x,size):
    return [x[i:i+size] for i in range(0,len(x),size)]
def main():
    parts=chunk(signal, SR//4)
    print("Total samples:", len(signal))
    print("Chunk size:", SR//4)
    print("Chunks:", len(parts))
    print("Chunk lengths:", [len(p) for p in parts])
if __name__ == "__main__":
    main()
