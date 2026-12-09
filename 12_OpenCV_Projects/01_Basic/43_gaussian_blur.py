"""Basic 43 - Gaussian blur

A Gaussian kernel gives nearby pixels more weight than distant ones.
It is the usual first step before edge detection.

Run:
    python 43_gaussian_blur.py
    python 43_gaussian_blur.py C:/photos/your_photo.jpg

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

TITLE = "Basic 43 - Gaussian blur"


def main(path=None, show=True):
    image = load_image(path)
    blurred = cv2.GaussianBlur(image, (15, 15), 0)
    panel = side_by_side(caption(image, "Original"),
                         caption(blurred, "Gaussian blur 15 x 15"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return blurred

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
