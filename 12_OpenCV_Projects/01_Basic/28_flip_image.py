"""Basic 28 - Flip an image

cv2.flip accepts 1 (horizontal), 0 (vertical) or -1 (both).  All
four versions are compared.

Run:
    python 28_flip_image.py
    python 28_flip_image.py C:/photos/your_photo.jpg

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

TITLE = "Basic 28 - Flip an image"


def main(path=None, show=True):
    image = load_image(path)
    horizontal = cv2.flip(image, 1)
    vertical = cv2.flip(image, 0)
    both = cv2.flip(image, -1)
    panel = side_by_side(caption(image, "Original"),
                         caption(horizontal, "flip = 1"),
                         caption(vertical, "flip = 0"),
                         caption(both, "flip = -1"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return both

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
