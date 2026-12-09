"""Basic 38 - Threshold to zero

THRESH_TOZERO keeps bright pixels and turns everything below the
threshold black; THRESH_TOZERO_INV does the opposite.

Run:
    python 38_threshold_to_zero.py
    python 38_threshold_to_zero.py C:/photos/your_photo.jpg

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

TITLE = "Basic 38 - Threshold to zero"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, kept = cv2.threshold(gray, 150, 255, cv2.THRESH_TOZERO)
    _, removed = cv2.threshold(gray, 150, 255, cv2.THRESH_TOZERO_INV)
    panel = side_by_side(caption(gray, "Grayscale"),
                         caption(kept, "TOZERO above 150"),
                         caption(removed, "TOZERO_INV above 150"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return kept

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
