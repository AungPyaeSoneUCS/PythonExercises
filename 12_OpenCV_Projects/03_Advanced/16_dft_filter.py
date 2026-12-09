"""Advanced 16 - Filter in the frequency domain

The 2D Fourier transform turns an image into frequencies.  Masking
low or high frequencies and transforming back gives blur or edge maps.

Run:
    python 16_dft_filter.py
    python 16_dft_filter.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 16 - Filter in the frequency domain"


def main(path=None, show=True):
    gray = cv2.cvtColor(cv2.resize(load_image(path), (360, 270)), cv2.COLOR_BGR2GRAY)
    spectrum = np.fft.fftshift(np.fft.fft2(gray.astype(np.float32)))
    height, width = gray.shape
    cy, cx = height // 2, width // 2
    yy, xx = np.mgrid[0:height, 0:width]
    radius = np.sqrt((yy - cy) ** 2 + (xx - cx) ** 2)
    low_pass = (radius <= 28).astype(np.float32)
    high_pass = 1.0 - low_pass

    def inverse(mask):
        filtered = np.fft.ifft2(np.fft.ifftshift(spectrum * mask)).real
        return np.clip(filtered, 0, 255).astype(np.uint8)

    low_image = inverse(low_pass)
    high_image = inverse(high_pass)
    log_spectrum = np.log1p(np.abs(spectrum))
    log_spectrum = cv2.normalize(log_spectrum, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    log_spectrum = cv2.applyColorMap(log_spectrum, cv2.COLORMAP_MAGMA)
    print("DFT size:", spectrum.shape, " low-pass radius:", 28)
    panel = side_by_side(caption(gray, "Input"),
                         caption(log_spectrum, "Log magnitude spectrum"),
                         caption(low_image, "Low frequencies"),
                         caption(high_image, "High frequencies"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return low_image

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
