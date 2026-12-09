"""Basic 31 - Translate an image

A translation matrix moves every pixel by (tx, ty).  Pixels pulled in
from outside the image are filled with white.

Run:
    python 31_translate_image.py
    python 31_translate_image.py C:/photos/your_photo.jpg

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

TITLE = "Basic 31 - Translate an image"


def main(path=None, show=True):
    image = load_image(path)
    height, width = image.shape[:2]
    matrix = np.float32([[1, 0, 120], [0, 1, 60]])
    moved = cv2.warpAffine(image, matrix, (width, height), borderValue=(255, 255, 255))
    print("Moved 120 px right and 60 px down")
    panel = side_by_side(caption(image, "Original"), caption(moved, "Translated"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return moved

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
