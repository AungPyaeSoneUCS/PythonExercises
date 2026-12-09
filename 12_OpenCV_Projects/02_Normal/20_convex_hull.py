"""Normal 20 - Convex hull

The convex hull is the smallest convex shape that contains a contour.
It is used to repair gaps and to find fingertips in hand tracking.

Run:
    python 20_convex_hull.py
    python 20_convex_hull.py C:/photos/your_photo.jpg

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

TITLE = "Normal 20 - Convex hull"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    centre = np.array([320, 210])
    points = []
    for i in range(10):
        radius = 170 if i % 2 == 0 else 65
        angle = -np.pi / 2 + i * np.pi / 5
        points.append([centre[0] + radius * np.cos(angle),
                       centre[1] + radius * np.sin(angle)])
    star = np.array(points, np.int32)
    cv2.fillPoly(mask, [star], 255)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contour = max(contours, key=cv2.contourArea)
    hull = cv2.convexHull(contour)
    view = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    cv2.drawContours(view, [contour], -1, (0, 0, 255), 2)
    cv2.drawContours(view, [hull], -1, (0, 255, 0), 2)
    for point in hull:
        cv2.circle(view, tuple(point[0]), 5, (255, 0, 0), -1)
    print("contour points:", len(contour), " hull points:", len(hull))
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
