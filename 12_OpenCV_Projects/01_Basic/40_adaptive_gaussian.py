"""Basic 40 - Adaptive Gaussian threshold

Like the mean version but the local threshold is a weighted Gaussian
average, which is smoother around edges.

Run:
    python 40_adaptive_gaussian.py
    python 40_adaptive_gaussian.py C:/photos/your_photo.jpg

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

TITLE = "Basic 40 - Adaptive Gaussian threshold"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    result = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY, 31, 8)
    panel = side_by_side(caption(gray, "Grayscale"),
                         caption(result, "Adaptive Gaussian, block 31, C 8"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return result

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
