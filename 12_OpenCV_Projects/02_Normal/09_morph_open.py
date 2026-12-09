"""Normal 09 - Opening removes noise

Opening is erosion followed by dilation.  It deletes small bright
specks while leaving large objects almost unchanged.

Run:
    python 09_morph_open.py
    python 09_morph_open.py C:/photos/your_photo.jpg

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

TITLE = "Normal 09 - Opening removes noise"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    cv2.rectangle(mask, (90, 140), (250, 300), 255, -1)
    cv2.circle(mask, (420, 220), 95, 255, -1)
    rng = np.random.default_rng(5)
    for _ in range(2500):
        x, y = int(rng.integers(0, 640)), int(rng.integers(0, 400))
        cv2.circle(mask, (x, y), int(rng.integers(1, 4)), 255, -1)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    print("white pixels before:", cv2.countNonZero(mask), " after:", cv2.countNonZero(opened))
    panel = side_by_side(caption(mask, "Mask + speckle noise"),
                         caption(opened, "After opening"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return opened

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
