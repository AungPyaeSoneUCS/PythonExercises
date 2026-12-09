"""Basic 39 - Adaptive mean threshold

A single global threshold fails on uneven lighting.  Adaptive
thresholding compares each pixel with the mean of its neighbourhood.

Run:
    python 39_adaptive_mean.py
    python 39_adaptive_mean.py C:/photos/your_photo.jpg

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

TITLE = "Basic 39 - Adaptive mean threshold"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    result = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                   cv2.THRESH_BINARY, 31, 10)
    panel = side_by_side(caption(gray, "Grayscale"),
                         caption(result, "Adaptive mean, block 31, C 10"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return result

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
