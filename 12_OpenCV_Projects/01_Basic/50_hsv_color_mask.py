"""Basic 50 - Mask a colour with HSV

Convert BGR to HSV, then use cv2.inRange to keep only the yellow sun.
HSV separates colour (hue) from brightness, which is easier to threshold.

Run:
    python 50_hsv_color_mask.py
    python 50_hsv_color_mask.py C:/photos/your_photo.jpg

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

TITLE = "Basic 50 - Mask a colour with HSV"


def main(path=None, show=True):
    image = load_image(path)
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    lower = np.array([15, 110, 110])
    upper = np.array([40, 255, 255])
    mask = cv2.inRange(hsv, lower, upper)
    masked = cv2.bitwise_and(image, image, mask=mask)
    print("Yellow pixels found:", int(np.count_nonzero(mask)))
    panel = side_by_side(caption(image, "Original"),
                         caption(mask, "Yellow mask"),
                         caption(masked, "Masked image"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return masked

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
