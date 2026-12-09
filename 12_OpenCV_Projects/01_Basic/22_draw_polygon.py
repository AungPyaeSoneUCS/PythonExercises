"""Basic 22 - Draw a polygon

Build a hexagon from a NumPy array of points, fill it with fillPoly
and outline it with polylines.

Run:
    python 22_draw_polygon.py
    python 22_draw_polygon.py C:/photos/your_photo.jpg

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

TITLE = "Basic 22 - Draw a polygon"


def main(path=None, show=True):
    image = load_image(path).copy()
    centre = np.array([360, 270])
    angles = np.linspace(0, 2 * np.pi, 7)[:-1] - np.pi / 2
    points = np.stack([centre[0] + 190 * np.cos(angles),
                       centre[1] + 190 * np.sin(angles)], axis=1).astype(np.int32)
    cv2.fillPoly(image, [points], (60, 120, 220), cv2.LINE_AA)
    cv2.polylines(image, [points], True, (255, 255, 255), 5, cv2.LINE_AA)
    for x, y in points:
        cv2.circle(image, (int(x), int(y)), 8, (0, 255, 255), -1, cv2.LINE_AA)
    if show:
        cv2.imshow(TITLE, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return image

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
