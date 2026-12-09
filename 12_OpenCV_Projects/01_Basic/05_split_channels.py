"""Basic 05 - Split the B, G and R channels

Use cv2.split to separate the blue, green and red planes.  Each plane
is shown in its own colour for comparison.

Run:
    python 05_split_channels.py
    python 05_split_channels.py C:/photos/your_photo.jpg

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

TITLE = "Basic 05 - Split the B, G and R channels"


def main(path=None, show=True):
    image = load_image(path)
    blue, green, red = cv2.split(image)
    zero = np.zeros_like(blue)
    blue_view = cv2.merge([blue, zero, zero])
    green_view = cv2.merge([zero, green, zero])
    red_view = cv2.merge([zero, zero, red])
    print("Channel shapes:", blue.shape, green.shape, red.shape)
    panel = side_by_side(caption(blue_view, "Blue channel"),
                         caption(green_view, "Green channel"),
                         caption(red_view, "Red channel"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return panel

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
