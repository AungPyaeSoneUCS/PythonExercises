"""Normal 44 - Denoise with non-local means

Gaussian noise is added on purpose, then removed with fastNlMeans.
PSNR measures how close the result is to the clean original.

Run:
    python 44_denoise_photo.py
    python 44_denoise_photo.py C:/photos/your_photo.jpg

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

TITLE = "Normal 44 - Denoise with non-local means"


def main(path=None, show=True):
    image = load_image(path)
    rng = np.random.default_rng(23)
    noise = rng.normal(0, 22, image.shape)
    noisy = np.clip(image.astype(np.float32) + noise, 0, 255).astype(np.uint8)
    denoised = cv2.fastNlMeansDenoisingColored(noisy, None, 10, 10, 7, 21)

    def psnr(clean, test):
        mse = np.mean((clean.astype(np.float32) - test.astype(np.float32)) ** 2)
        return 10 * math.log10(255 * 255 / mse)

    print(f"PSNR noisy   : {psnr(image, noisy):.2f} dB")
    print(f"PSNR denoised: {psnr(image, denoised):.2f} dB")
    panel = side_by_side(caption(noisy, "Noisy"),
                         caption(denoised, "Non-local means"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return denoised

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
