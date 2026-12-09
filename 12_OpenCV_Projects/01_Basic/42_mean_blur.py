"""Basic 42 - Mean blur

A mean filter replaces each pixel with the average of its 11 x 11
neighbourhood, softening noise and detail.

Run:
    python 42_mean_blur.py
    python 42_mean_blur.py C:/photos/your_photo.jpg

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

TITLE = "Basic 42 - Mean blur"


def main(path=None, show=True):
    image = load_image(path)
    blurred = cv2.blur(image, (11, 11))
    panel = side_by_side(caption(image, "Original"),
                         caption(blurred, "Mean blur 11 x 11"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return blurred

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
