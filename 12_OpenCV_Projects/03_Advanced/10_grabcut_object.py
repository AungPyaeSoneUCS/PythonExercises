"""Advanced 10 - Cut an object out with GrabCut

GrabCut labels pixels as foreground or background using colour models.
A rectangle around the object is enough to start it.

Run:
    python 10_grabcut_object.py
    python 10_grabcut_object.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 10 - Cut an object out with GrabCut"


def main(path=None, show=True):
    image = load_image(path)
    rect = (45, 300, 190, 190)
    mask = np.zeros(image.shape[:2], np.uint8)
    background_model = np.zeros((1, 65), np.float64)
    foreground_model = np.zeros((1, 65), np.float64)
    working = image.copy()
    cv2.grabCut(working, mask, rect, background_model, foreground_model,
                5, cv2.GC_INIT_WITH_RECT)
    foreground = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    foreground = cv2.morphologyEx(foreground, cv2.MORPH_OPEN,
                                  cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    cutout = cv2.bitwise_and(image, image, mask=foreground)
    white = np.full_like(image, 255)
    white[foreground > 0] = cutout[foreground > 0]
    overlay = image.copy()
    overlay[foreground > 0] = (0.45 * overlay[foreground > 0] +
                               0.55 * np.array([60, 220, 60])).astype(np.uint8)
    print("foreground pixels:", int(np.count_nonzero(foreground)))
    panel = side_by_side(caption(image, "Input"), caption(overlay, "GrabCut mask"),
                         caption(white, "Extracted object"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return white

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
