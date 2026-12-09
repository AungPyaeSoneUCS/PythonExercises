"""Basic 11 - Blend two images

cv2.addWeighted mixes two pictures with weights that add up to 1.0.
Here the second picture is a mirror image of the first.

Run:
    python 11_blend_images.py
    python 11_blend_images.py C:/photos/your_photo.jpg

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

TITLE = "Basic 11 - Blend two images"


def main(path=None, show=True):
    image = load_image(path)
    mirror = cv2.flip(image, 1)
    blend = cv2.addWeighted(image, 0.6, mirror, 0.4, 0.0)
    panel = side_by_side(caption(image, "Original"),
                         caption(mirror, "Mirrored"),
                         caption(blend, "60 % + 40 % blend"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return blend

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
