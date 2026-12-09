"""Basic 33 - Read and write single pixels

Pixels are addressed as image[y, x] and return BGR values.  The
project reads a few points, marks them and writes a white square.

Run:
    python 33_pixel_access.py
    python 33_pixel_access.py C:/photos/your_photo.jpg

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

TITLE = "Basic 33 - Read and write single pixels"


def main(path=None, show=True):
    image = load_image(path).copy()
    height, width = image.shape[:2]
    points = [(width // 2, height // 2), (100, 100), (width - 100, height - 100)]
    for x, y in points:
        blue, green, red = image[y, x]
        print(f"pixel ({x:3d},{y:3d}) -> B={blue:3d} G={green:3d} R={red:3d}")
        cv2.drawMarker(image, (x, y), (0, 0, 255), cv2.MARKER_CROSS, 28, 3)
    image[height // 2 - 10:height // 2 + 10, width // 2 - 10:width // 2 + 10] = (255, 255, 255)
    patch = image[height // 2 - 70:height // 2 + 70, width // 2 - 70:width // 2 + 70]
    zoom = cv2.resize(patch, (280, 280), interpolation=cv2.INTER_NEAREST)
    panel = side_by_side(caption(image, "Marked pixels"),
                         caption(zoom, "Nearest-neighbour zoom"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return panel

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
