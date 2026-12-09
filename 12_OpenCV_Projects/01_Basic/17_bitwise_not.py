"""Basic 17 - Invert a binary mask

cv2.bitwise_not flips black and white in a binary mask, which is a
common way to select the background instead of the object.

Run:
    python 17_bitwise_not.py
    python 17_bitwise_not.py C:/photos/your_photo.jpg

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

TITLE = "Basic 17 - Invert a binary mask"


def main(path=None, show=True):
    mask = np.zeros((400, 640, 3), np.uint8)
    cv2.circle(mask, (320, 200), 140, (255, 255, 255), -1)
    inverted = cv2.bitwise_not(mask)
    panel = side_by_side(caption(mask, "Mask"),
                         caption(inverted, "NOT mask"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return inverted

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
