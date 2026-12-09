"""Basic 13 - Subtract a constant image

Subtracting a plain grey image darkens the picture while values
never drop below zero (cv2.subtract clamps the result).

Run:
    python 13_subtract_images.py
    python 13_subtract_images.py C:/photos/your_photo.jpg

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

TITLE = "Basic 13 - Subtract a constant image"


def main(path=None, show=True):
    image = load_image(path)
    amount = np.full_like(image, 100)
    darker = cv2.subtract(image, amount)
    panel = side_by_side(caption(image, "Original"),
                         caption(darker, "After subtracting 100"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return darker

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
