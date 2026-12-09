"""Advanced 15 - Compress with SVD

Singular value decomposition keeps only the strongest r singular values.
Even a handful of values captures the broad structure of a picture.

Run:
    python 15_svd_compress.py
    python 15_svd_compress.py C:/photos/your_photo.jpg

Press any key in the image window to close it.  When no image path is given
(or it cannot be read) a generated sample image is used, so every project
runs without downloading anything.
"""
import math
import random
import sys
import time
from pathlib import Path

import cv2
import numpy as np

from _helpers import caption, load_image, sample_image, save_output, side_by_side

TITLE = "Advanced 15 - Compress with SVD"


def main(path=None, show=True):
    gray = cv2.cvtColor(cv2.resize(load_image(path), (360, 270)), cv2.COLOR_BGR2GRAY)
    u_matrix, singular, vt_matrix = np.linalg.svd(gray.astype(np.float32),
                                                  full_matrices=False)
    print("singular values:", len(singular), " largest:", round(float(singular[0]), 1))
    panels = [caption(gray, "Original")]
    for rank in (5, 20, 60):
        rebuilt = np.dot(u_matrix[:, :rank] * singular[:rank], vt_matrix[:rank, :])
        rebuilt = np.clip(rebuilt, 0, 255).astype(np.uint8)
        mse = np.mean((gray.astype(np.float32) - rebuilt.astype(np.float32)) ** 2)
        psnr = 10 * math.log10(255 * 255 / max(mse, 1e-6))
        energy = 100 * np.sum(singular[:rank] ** 2) / np.sum(singular ** 2)
        print(f"rank {rank:2d}: PSNR={psnr:5.2f} dB  energy={energy:5.1f}%")
        panels.append(caption(rebuilt, f"rank {rank}  PSNR {psnr:.1f} dB"))
    panel = side_by_side(*panels)
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return panels[2]

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
