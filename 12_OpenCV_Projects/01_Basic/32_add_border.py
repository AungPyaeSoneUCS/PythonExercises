"""Basic 32 - Add a border

cv2.copyMakeBorder can add constant, replicated, reflected or wrapped
borders.  All four styles are shown here.

Run:
    python 32_add_border.py
    python 32_add_border.py C:/photos/your_photo.jpg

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

TITLE = "Basic 32 - Add a border"


def main(path=None, show=True):
    image = cv2.resize(load_image(path), (360, 270))
    constant = cv2.copyMakeBorder(image, 30, 30, 30, 30, cv2.BORDER_CONSTANT, value=(0, 0, 0))
    replicate = cv2.copyMakeBorder(image, 30, 30, 30, 30, cv2.BORDER_REPLICATE)
    reflect = cv2.copyMakeBorder(image, 30, 30, 30, 30, cv2.BORDER_REFLECT)
    wrap = cv2.copyMakeBorder(image, 30, 30, 30, 30, cv2.BORDER_WRAP)
    panel = side_by_side(caption(constant, "Constant"),
                         caption(replicate, "Replicate"),
                         caption(reflect, "Reflect"),
                         caption(wrap, "Wrap"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return replicate

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
