"""Normal 37 - Hough circles

HoughCircles finds circular edges without needing a clean binary
mask.  It returns centre, radius and a confidence for each circle.

Run:
    python 37_hough_circles.py
    python 37_hough_circles.py C:/photos/your_photo.jpg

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

TITLE = "Normal 37 - Hough circles"


def main(path=None, show=True):
    canvas = np.full((480, 660, 3), 245, np.uint8)
    truth = [(150, 160, 50), (360, 200, 70), (540, 360, 55)]
    for x, y, radius in truth:
        cv2.circle(canvas, (x, y), radius, (30, 30, 30), 3, cv2.LINE_AA)
        cv2.circle(canvas, (x, y), 4, (0, 0, 0), -1)
    gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 5)
    circles = cv2.HoughCircles(gray, cv2.HOUGH_GRADIENT, dp=1.2, minDist=90,
                               param1=90, param2=30, minRadius=25, maxRadius=95)
    view = canvas.copy()
    if circles is not None:
        for x, y, radius in np.round(circles[0]).astype(int):
            cv2.circle(view, (x, y), radius, (0, 0, 255), 3, cv2.LINE_AA)
            cv2.putText(view, f"r={radius}", (x - 35, y - radius - 8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 255), 2, cv2.LINE_AA)
            print(f"circle centre=({x},{y}) radius={radius}")
    print("circles found:", 0 if circles is None else len(circles[0]))
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
