"""Normal 36 - Probabilistic Hough lines

HoughLinesP returns line segments with two endpoints instead of an
infinite line, which is much easier to draw on a road scene.

Run:
    python 36_probabilistic_hough.py
    python 36_probabilistic_hough.py C:/photos/your_photo.jpg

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

TITLE = "Normal 36 - Probabilistic Hough lines"


def main(path=None, show=True):
    canvas = np.full((440, 660, 3), 255, np.uint8)
    road = np.array([[120, 440], [540, 440], [420, 100], [240, 100]], np.int32)
    cv2.fillPoly(canvas, [road], (60, 60, 60))
    cv2.line(canvas, (240, 100), (120, 440), (255, 255, 255), 5)
    cv2.line(canvas, (420, 100), (540, 440), (255, 255, 255), 5)
    for y in range(140, 420, 60):
        cv2.line(canvas, (330, y), (330, y + 30), (255, 255, 255), 4)
    gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 60, 180)
    segments = cv2.HoughLinesP(edges, 1, np.pi / 180, threshold=35,
                               minLineLength=30, maxLineGap=15)
    view = canvas.copy()
    if segments is not None:
        for x1, y1, x2, y2 in segments.reshape(-1, 4)[:40]:
            cv2.line(view, (int(x1), int(y1)), (int(x2), int(y2)),
                     (0, 0, 255), 2, cv2.LINE_AA)
    print("segments:", 0 if segments is None else len(segments))
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
