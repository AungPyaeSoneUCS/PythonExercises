"""Basic 21 - Draw rotated ellipses

cv2.ellipse takes a centre, two axes, a rotation angle and a start
and end angle in degrees.

Run:
    python 21_draw_ellipse.py
    python 21_draw_ellipse.py C:/photos/your_photo.jpg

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

TITLE = "Basic 21 - Draw rotated ellipses"


def main(path=None, show=True):
    image = load_image(path).copy()
    cv2.ellipse(image, (360, 270), (200, 90), 25, 0, 360, (0, 255, 255), 5, cv2.LINE_AA)
    cv2.ellipse(image, (360, 270), (120, 60), -20, 0, 360, (255, 0, 255), 4, cv2.LINE_AA)
    cv2.ellipse(image, (360, 270), (220, 120), 0, 0, 180, (0, 0, 255), 6, cv2.LINE_AA)
    if show:
        cv2.imshow(TITLE, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return image

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
