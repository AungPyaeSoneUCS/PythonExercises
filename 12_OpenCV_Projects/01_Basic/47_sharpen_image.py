"""Basic 47 - Sharpen with a kernel

cv2.filter2D applies a custom convolution kernel.  This one boosts
the centre pixel and subtracts its four neighbours.

Run:
    python 47_sharpen_image.py
    python 47_sharpen_image.py C:/photos/your_photo.jpg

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

TITLE = "Basic 47 - Sharpen with a kernel"


def main(path=None, show=True):
    image = load_image(path)
    kernel = np.array([[0, -1, 0],
                       [-1, 5, -1],
                       [0, -1, 0]], np.float32)
    sharp = cv2.filter2D(image, -1, kernel)
    panel = side_by_side(caption(image, "Original"),
                         caption(sharp, "Sharpen kernel"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return sharp

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
