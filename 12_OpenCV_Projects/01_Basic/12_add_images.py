"""Basic 12 - Add two images safely

cv2.add saturates at 255 instead of wrapping around like NumPy
uint8 addition.  The second image is a brightened copy.

Run:
    python 12_add_images.py
    python 12_add_images.py C:/photos/your_photo.jpg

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

TITLE = "Basic 12 - Add two images safely"


def main(path=None, show=True):
    image = load_image(path)
    bright = cv2.convertScaleAbs(image, alpha=1.0, beta=80)
    added = cv2.add(image, bright)
    panel = side_by_side(caption(image, "Original"),
                         caption(bright, "Brightened copy"),
                         caption(added, "cv2.add result"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return added

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
