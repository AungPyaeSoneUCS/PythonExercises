"""Basic 46 - Box filter

A box filter is an unweighted mean over a rectangle.  Setting
normalize=False sums the neighbourhood instead.

Run:
    python 46_box_filter.py
    python 46_box_filter.py C:/photos/your_photo.jpg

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

TITLE = "Basic 46 - Box filter"


def main(path=None, show=True):
    image = load_image(path)
    blurred = cv2.boxFilter(image, -1, (9, 9), normalize=True)
    summed = cv2.boxFilter(image, -1, (5, 5), normalize=False)
    panel = side_by_side(caption(image, "Original"),
                         caption(blurred, "Box filter 9 x 9, normalised"),
                         caption(summed, "Box filter 5 x 5, summed"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return blurred

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
