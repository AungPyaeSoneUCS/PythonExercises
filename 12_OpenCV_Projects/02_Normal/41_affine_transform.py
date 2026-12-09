"""Normal 41 - Affine transform

getAffineTransform needs only three point pairs.  It preserves
parallel lines, which is enough for rotation, scaling and shearing.

Run:
    python 41_affine_transform.py
    python 41_affine_transform.py C:/photos/your_photo.jpg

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

TITLE = "Normal 41 - Affine transform"


def main(path=None, show=True):
    image = load_image(path)
    height, width = image.shape[:2]
    source = np.float32([[70, 70], [width - 70, 90], [100, height - 70]])
    destination = np.float32([[120, 130], [width - 120, 60], [160, height - 60]])
    matrix = cv2.getAffineTransform(source, destination)
    warped = cv2.warpAffine(image, matrix, (width, height), borderValue=(255, 255, 255))
    left = image.copy()
    right = warped.copy()
    for points, colour in [(source, (0, 255, 0)), (destination, (0, 0, 255))]:
        cv2.polylines(left, [points.astype(np.int32)], True, colour, 3)
        for x, y in points.astype(int):
            cv2.circle(left, (x, y), 7, colour, -1)
    print("affine matrix:\n", np.round(matrix, 2))
    panel = side_by_side(caption(left, "Three control points"),
                         caption(right, "Affine result"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return warped

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
