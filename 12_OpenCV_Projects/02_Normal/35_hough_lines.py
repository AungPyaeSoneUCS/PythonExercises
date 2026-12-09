"""Normal 35 - Hough lines

HoughLines turns edge points into (rho, theta) lines.  Every edge
pixel votes for all lines that could pass through it.

Run:
    python 35_hough_lines.py
    python 35_hough_lines.py C:/photos/your_photo.jpg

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

TITLE = "Normal 35 - Hough lines"


def main(path=None, show=True):
    canvas = np.full((440, 660, 3), 255, np.uint8)
    lines_to_draw = [((60, 360), (600, 90)), ((80, 80), (600, 380)),
                     ((100, 220), (560, 220)), ((300, 60), (300, 400)),
                     ((120, 400), (520, 60))]
    for start, end in lines_to_draw:
        cv2.line(canvas, start, end, (0, 0, 0), 3, cv2.LINE_AA)
    gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    lines = cv2.HoughLines(edges, 1, np.pi / 180, 130)
    view = canvas.copy()
    count = 0
    if lines is not None:
        for line in lines[:12]:
            rho, theta = line[0]
            a, b = math.cos(theta), math.sin(theta)
            x0, y0 = a * rho, b * rho
            x1, y1 = int(x0 + 1000 * -b), int(y0 + 1000 * a)
            x2, y2 = int(x0 - 1000 * -b), int(y0 - 1000 * a)
            cv2.line(view, (x1, y1), (x2, y2), (0, 0, 255), 2, cv2.LINE_AA)
            count += 1
    print("Hough lines returned:", 0 if lines is None else len(lines), " drawn:", count)
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
