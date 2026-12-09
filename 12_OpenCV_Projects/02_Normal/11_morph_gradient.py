"""Normal 11 - Morphological gradient

The gradient is dilation minus erosion, leaving a thick outline around
every white object.

Run:
    python 11_morph_gradient.py
    python 11_morph_gradient.py C:/photos/your_photo.jpg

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

TITLE = "Normal 11 - Morphological gradient"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    cv2.rectangle(mask, (80, 140), (250, 300), 255, -1)
    cv2.circle(mask, (420, 210), 95, 255, -1)
    cv2.fillPoly(mask, [np.array([[470, 340], [560, 190], [630, 340]], np.int32)], 255)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    gradient = cv2.morphologyEx(mask, cv2.MORPH_GRADIENT, kernel)
    panel = side_by_side(caption(mask, "Mask"),
                         caption(cv2.bitwise_not(gradient), "Gradient outline"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return gradient

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
