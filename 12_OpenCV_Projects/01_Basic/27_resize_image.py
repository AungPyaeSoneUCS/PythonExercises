"""Basic 27 - Resize an image

Shrink to 25 %, shrink to 50 % and enlarge to 150 % with cv2.resize.
Different interpolation methods are used for shrinking and growing.

Run:
    python 27_resize_image.py
    python 27_resize_image.py C:/photos/your_photo.jpg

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

TITLE = "Basic 27 - Resize an image"


def main(path=None, show=True):
    image = load_image(path)
    small = cv2.resize(image, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA)
    medium = cv2.resize(image, None, fx=0.50, fy=0.50, interpolation=cv2.INTER_AREA)
    large = cv2.resize(image, None, fx=1.50, fy=1.50, interpolation=cv2.INTER_CUBIC)
    print("Sizes:", small.shape[:2], medium.shape[:2], large.shape[:2])
    panel = side_by_side(caption(small, "25 %"),
                         caption(medium, "50 %"),
                         caption(large, "150 %"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return medium

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
