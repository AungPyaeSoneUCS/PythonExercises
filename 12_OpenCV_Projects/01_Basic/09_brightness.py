"""Basic 09 - Change brightness

Add a constant to every pixel with cv2.convertScaleAbs and compare a
darker, normal and brighter version.

Run:
    python 09_brightness.py
    python 09_brightness.py C:/photos/your_photo.jpg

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

TITLE = "Basic 09 - Change brightness"


def main(path=None, show=True):
    image = load_image(path)
    darker = cv2.convertScaleAbs(image, alpha=1.0, beta=-70)
    brighter = cv2.convertScaleAbs(image, alpha=1.0, beta=70)
    panel = side_by_side(caption(darker, "beta = -70"),
                         caption(image, "beta = 0"),
                         caption(brighter, "beta = +70"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return brighter

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
