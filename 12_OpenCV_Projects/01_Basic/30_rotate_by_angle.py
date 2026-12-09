"""Basic 30 - Rotate by any angle

Build a rotation matrix around the centre with cv2.getRotationMatrix2D
and apply it with cv2.warpAffine.  The canvas is enlarged to fit.

Run:
    python 30_rotate_by_angle.py
    python 30_rotate_by_angle.py C:/photos/your_photo.jpg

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

TITLE = "Basic 30 - Rotate by any angle"


def main(path=None, show=True):
    image = load_image(path)
    height, width = image.shape[:2]
    centre = (width / 2, height / 2)
    matrix = cv2.getRotationMatrix2D(centre, 25, 1.0)
    cos, sin = abs(matrix[0, 0]), abs(matrix[0, 1])
    new_w = int(height * sin + width * cos)
    new_h = int(height * cos + width * sin)
    matrix[0, 2] += new_w / 2 - centre[0]
    matrix[1, 2] += new_h / 2 - centre[1]
    rotated = cv2.warpAffine(image, matrix, (new_w, new_h),
                             borderValue=(255, 255, 255))
    panel = side_by_side(caption(image, "Original"), caption(rotated, "Rotated 25 degrees"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return rotated

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
