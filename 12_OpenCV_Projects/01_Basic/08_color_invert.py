"""Basic 08 - Invert the colours

Build a photographic negative with cv2.bitwise_not, which turns
every value v into 255 - v.

Run:
    python 08_color_invert.py
    python 08_color_invert.py C:/photos/your_photo.jpg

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

TITLE = "Basic 08 - Invert the colours"


def main(path=None, show=True):
    image = load_image(path)
    negative = cv2.bitwise_not(image)
    panel = side_by_side(caption(image, "Original"), caption(negative, "Negative"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return negative

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
