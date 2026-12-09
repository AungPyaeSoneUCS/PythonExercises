"""Normal 07 - Erode a mask

Erosion shrinks white regions by one kernel neighbourhood.  It removes
small specks and separates objects that just touch.

Run:
    python 07_erode_image.py
    python 07_erode_image.py C:/photos/your_photo.jpg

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

TITLE = "Normal 07 - Erode a mask"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    cv2.rectangle(mask, (80, 120), (260, 300), 255, -1)
    cv2.circle(mask, (420, 210), 100, 255, -1)
    cv2.circle(mask, (560, 320), 35, 255, -1)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))
    eroded = cv2.erode(mask, kernel, iterations=2)
    print("white before:", cv2.countNonZero(mask), " after:", cv2.countNonZero(eroded))
    panel = side_by_side(caption(mask, "Mask"), caption(eroded, "Eroded 2 x 11 px"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return eroded

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
