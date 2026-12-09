"""Normal 19 - Approximate polygons

cv2.approxPolyDP simplifies a contour.  The number of remaining
vertices is a simple way to recognise triangles and rectangles.

Run:
    python 19_contour_approx_polygon.py
    python 19_contour_approx_polygon.py C:/photos/your_photo.jpg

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

TITLE = "Normal 19 - Approximate polygons"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    cv2.rectangle(mask, (70, 150), (240, 310), 255, -1)
    cv2.circle(mask, (400, 220), 90, 255, -1)
    cv2.fillPoly(mask, [np.array([[450, 330], [540, 180], [630, 330]], np.int32)], 255)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    view = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    for contour in contours:
        perimeter = cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, 0.03 * perimeter, True)
        cv2.drawContours(view, [approx], -1, (0, 255, 0), 3)
        for point in approx:
            cv2.circle(view, tuple(point[0]), 5, (0, 0, 255), -1)
        x, y, w, h = cv2.boundingRect(approx)
        cv2.putText(view, f"{len(approx)} sides", (x, y - 8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2, cv2.LINE_AA)
        print("vertices:", len(approx))
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
