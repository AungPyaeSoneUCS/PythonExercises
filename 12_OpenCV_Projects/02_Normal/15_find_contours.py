"""Normal 15 - Find contours

cv2.findContours traces the boundary of every white region.  Each
contour is a NumPy array of (x, y) points ready for measuring.

Run:
    python 15_find_contours.py
    python 15_find_contours.py C:/photos/your_photo.jpg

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

TITLE = "Normal 15 - Find contours"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    cv2.rectangle(mask, (70, 150), (240, 310), 255, -1)
    cv2.circle(mask, (400, 220), 90, 255, -1)
    cv2.fillPoly(mask, [np.array([[450, 330], [540, 180], [630, 330]], np.int32)], 255)
    contours, hierarchy = cv2.findContours(mask, cv2.RETR_EXTERNAL,
                                           cv2.CHAIN_APPROX_SIMPLE)
    print("contours found:", len(contours))
    view = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    cv2.drawContours(view, contours, -1, (0, 0, 255), 3)
    for index, contour in enumerate(contours):
        x, y, w, h = cv2.boundingRect(contour)
        cv2.putText(view, f"#{index + 1}", (x, y - 8), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 255, 0), 2, cv2.LINE_AA)
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
