"""Basic 44 - Median blur

The median filter is excellent at removing salt-and-pepper noise
because a few extreme pixels cannot change the median.

Run:
    python 44_median_blur.py
    python 44_median_blur.py C:/photos/your_photo.jpg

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

TITLE = "Basic 44 - Median blur"


def main(path=None, show=True):
    image = load_image(path)
    noisy = image.copy()
    rng = np.random.default_rng(42)
    count = 9000
    xs = rng.integers(0, image.shape[1], count)
    ys = rng.integers(0, image.shape[0], count)
    noisy[ys, xs] = rng.choice([0, 255], size=(count, 1))
    clean = cv2.medianBlur(noisy, 7)
    panel = side_by_side(caption(noisy, "Salt-and-pepper noise"),
                         caption(clean, "Median blur 7 x 7"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return clean

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
