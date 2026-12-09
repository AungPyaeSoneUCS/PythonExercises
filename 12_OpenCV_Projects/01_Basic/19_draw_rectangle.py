"""Basic 19 - Draw rectangles

cv2.rectangle can draw an outline or a filled shape.  This project
shows both styles.

Run:
    python 19_draw_rectangle.py
    python 19_draw_rectangle.py C:/photos/your_photo.jpg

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

TITLE = "Basic 19 - Draw rectangles"


def main(path=None, show=True):
    image = load_image(path).copy()
    cv2.rectangle(image, (60, 60), (300, 240), (0, 255, 0), 5, cv2.LINE_AA)
    cv2.rectangle(image, (380, 60), (660, 240), (0, 0, 255), -1, cv2.LINE_AA)
    cv2.rectangle(image, (60, 300), (660, 470), (255, 255, 255), 3, cv2.LINE_AA)
    if show:
        cv2.imshow(TITLE, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return image

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
