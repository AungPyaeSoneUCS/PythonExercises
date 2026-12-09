"""Basic 45 - Bilateral filter

A bilateral filter blurs similar nearby pixels but preserves strong
edges, giving a smooth picture with sharp outlines.

Run:
    python 45_bilateral_filter.py
    python 45_bilateral_filter.py C:/photos/your_photo.jpg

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

TITLE = "Basic 45 - Bilateral filter"


def main(path=None, show=True):
    image = load_image(path)
    smooth = cv2.bilateralFilter(image, 9, 75, 75)
    panel = side_by_side(caption(image, "Original"),
                         caption(smooth, "Bilateral d=9"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return smooth

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
