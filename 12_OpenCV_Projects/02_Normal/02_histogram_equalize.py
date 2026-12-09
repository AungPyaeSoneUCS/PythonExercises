"""Normal 02 - Histogram equalisation

cv2.equalizeHist spreads the brightness values across the full range,
which often improves contrast in dark or washed-out photographs.

Run:
    python 02_histogram_equalize.py
    python 02_histogram_equalize.py C:/photos/your_photo.jpg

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

TITLE = "Normal 02 - Histogram equalisation"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    equalized = cv2.equalizeHist(gray)
    print("Before: mean", round(float(gray.mean()), 1), "std", round(float(gray.std()), 1))
    print("After : mean", round(float(equalized.mean()), 1), "std", round(float(equalized.std()), 1))
    panel = side_by_side(caption(gray, "Original grey"),
                         caption(equalized, "Equalised"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return equalized

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
