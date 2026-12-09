"""Normal 08 - Dilate a mask

Dilation grows white regions and joins nearby parts.  Thin lines and
small gaps become thick and connected.

Run:
    python 08_dilate_image.py
    python 08_dilate_image.py C:/photos/your_photo.jpg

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

TITLE = "Normal 08 - Dilate a mask"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    cv2.line(mask, (80, 170), (560, 170), 255, 2)
    cv2.line(mask, (80, 240), (560, 240), 255, 2)
    cv2.circle(mask, (320, 320), 45, 255, 2)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    dilated = cv2.dilate(mask, kernel, iterations=2)
    print("white before:", cv2.countNonZero(mask), " after:", cv2.countNonZero(dilated))
    panel = side_by_side(caption(mask, "Thin mask"), caption(dilated, "Dilated"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return dilated

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
