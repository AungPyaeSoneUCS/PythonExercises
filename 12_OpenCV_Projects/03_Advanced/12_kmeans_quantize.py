"""Advanced 12 - Reduce colours with k-means

cv2.kmeans groups the pixels of a photo into k colour clusters.  Using
fewer clusters gives a poster-like image with a tiny palette.

Run:
    python 12_kmeans_quantize.py
    python 12_kmeans_quantize.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 12 - Reduce colours with k-means"


def main(path=None, show=True):
    image = cv2.resize(load_image(path), (360, 270))
    pixels = image.reshape(-1, 3).astype(np.float32)
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0)
    results = []
    for clusters in (2, 4, 8):
        compactness, labels, centres = cv2.kmeans(
            pixels, clusters, None, criteria, 3, cv2.KMEANS_PP_CENTERS)
        palette = np.clip(centres, 0, 255).astype(np.uint8)
        quantized = palette[labels.ravel()].reshape(image.shape)
        mse = np.mean((image.astype(np.float32) - quantized.astype(np.float32)) ** 2)
        psnr = 10 * math.log10(255 * 255 / max(mse, 1e-6))
        print(f"k={clusters}: compactness={compactness:11.1f}  PSNR={psnr:5.2f} dB")
        results.append((clusters, quantized))
    panel = side_by_side(caption(image, "Original"),
                         caption(results[0][1], "k = 2"),
                         caption(results[1][1], "k = 4"),
                         caption(results[2][1], "k = 8"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return results[1][1]

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
