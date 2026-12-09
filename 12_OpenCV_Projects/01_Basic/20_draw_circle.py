"""Basic 20 - Draw circles

Concentric circles with different colours and thicknesses.  A
thickness of -1 fills the circle.

Run:
    python 20_draw_circle.py
    python 20_draw_circle.py C:/photos/your_photo.jpg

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

TITLE = "Basic 20 - Draw circles"


def main(path=None, show=True):
    image = load_image(path).copy()
    cv2.circle(image, (360, 270), 190, (255, 255, 255), 4, cv2.LINE_AA)
    cv2.circle(image, (360, 270), 130, (0, 255, 255), 6, cv2.LINE_AA)
    cv2.circle(image, (360, 270), 60, (0, 0, 255), -1, cv2.LINE_AA)
    cv2.circle(image, (600, 120), 45, (0, 255, 0), -1, cv2.LINE_AA)
    if show:
        cv2.imshow(TITLE, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return image

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
