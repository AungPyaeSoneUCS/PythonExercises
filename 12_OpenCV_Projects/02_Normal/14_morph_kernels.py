"""Normal 14 - Compare structuring elements

The kernel shape changes the result.  A horizontal rectangle keeps
horizontal lines, an ellipse rounds corners, and a cross is directional.

Run:
    python 14_morph_kernels.py
    python 14_morph_kernels.py C:/photos/your_photo.jpg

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

TITLE = "Normal 14 - Compare structuring elements"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    cv2.line(mask, (80, 120), (560, 120), 255, 3)
    cv2.line(mask, (320, 60), (320, 340), 255, 3)
    cv2.circle(mask, (160, 280), 60, 255, -1)
    rect = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 5))
    ellipse = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
    cross = cv2.getStructuringElement(cv2.MORPH_CROSS, (13, 13))
    panel = side_by_side(caption(mask, "Original mask"),
                         caption(cv2.dilate(mask, rect), "RECT 25 x 5"),
                         caption(cv2.dilate(mask, ellipse), "ELLIPSE 15"),
                         caption(cv2.dilate(mask, cross), "CROSS 13"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return panel

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
