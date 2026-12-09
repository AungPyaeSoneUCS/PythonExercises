"""Basic 41 - Otsu automatic threshold

Otsu's method searches all 256 thresholds and picks the one that
best separates the two grey-value groups.  A little blur helps it.

Run:
    python 41_otsu_threshold.py
    python 41_otsu_threshold.py C:/photos/your_photo.jpg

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

TITLE = "Basic 41 - Otsu automatic threshold"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    value, result = cv2.threshold(blurred, 0, 255,
                                  cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    print("Otsu chose threshold:", value)
    panel = side_by_side(caption(gray, "Grayscale"),
                         caption(result, f"Otsu threshold = {value:.0f}"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return result

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
