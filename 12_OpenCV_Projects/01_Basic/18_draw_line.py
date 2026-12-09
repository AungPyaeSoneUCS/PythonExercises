"""Basic 18 - Draw straight lines

Draw two anti-aliased diagonal lines with cv2.line.  The last two
arguments are thickness and line type.

Run:
    python 18_draw_line.py
    python 18_draw_line.py C:/photos/your_photo.jpg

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

TITLE = "Basic 18 - Draw straight lines"


def main(path=None, show=True):
    image = load_image(path).copy()
    cv2.line(image, (60, 470), (660, 70), (0, 0, 255), 8, cv2.LINE_AA)
    cv2.line(image, (60, 70), (660, 470), (255, 255, 0), 8, cv2.LINE_AA)
    cv2.line(image, (60, 270), (660, 270), (255, 255, 255), 3, cv2.LINE_AA)
    print("Drew two diagonals and one horizontal line")
    if show:
        cv2.imshow(TITLE, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return image

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
