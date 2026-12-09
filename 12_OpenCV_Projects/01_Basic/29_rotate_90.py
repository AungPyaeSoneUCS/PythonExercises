"""Basic 29 - Rotate in 90 degree steps

cv2.rotate turns an image by exact multiples of 90 degrees without
any interpolation.

Run:
    python 29_rotate_90.py
    python 29_rotate_90.py C:/photos/your_photo.jpg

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

TITLE = "Basic 29 - Rotate in 90 degree steps"


def main(path=None, show=True):
    image = load_image(path)
    clockwise = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
    counter = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)
    half = cv2.rotate(image, cv2.ROTATE_180)
    panel = side_by_side(caption(clockwise, "90 clockwise"),
                         caption(counter, "90 counter-clockwise"),
                         caption(half, "180 degrees"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return clockwise

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
