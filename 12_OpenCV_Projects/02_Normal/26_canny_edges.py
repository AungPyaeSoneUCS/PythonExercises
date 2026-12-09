"""Normal 26 - Canny edge detection

Canny uses two thresholds: strong edges survive, weak edges survive
only when connected to a strong one.  Three settings are compared.

Run:
    python 26_canny_edges.py
    python 26_canny_edges.py C:/photos/your_photo.jpg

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

TITLE = "Normal 26 - Canny edge detection"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    low = cv2.Canny(blurred, 30, 90)
    medium = cv2.Canny(blurred, 60, 160)
    high = cv2.Canny(blurred, 120, 240)
    print("edge pixels:", np.count_nonzero(low), np.count_nonzero(medium), np.count_nonzero(high))
    panel = side_by_side(caption(low, "30 / 90"),
                         caption(medium, "60 / 160"),
                         caption(high, "120 / 240"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return medium

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
