"""Normal 03 - Equalise a colour image

Equalising the R, G and B channels separately distorts colours.  The
usual approach is to equalise only the Y (luminance) plane of YCrCb.

Run:
    python 03_histogram_equalize_color.py
    python 03_histogram_equalize_color.py C:/photos/your_photo.jpg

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

TITLE = "Normal 03 - Equalise a colour image"


def main(path=None, show=True):
    image = load_image(path)
    y_cr_cb = cv2.cvtColor(image, cv2.COLOR_BGR2YCrCb)
    y, cr, cb = cv2.split(y_cr_cb)
    y = cv2.equalizeHist(y)
    equalized = cv2.cvtColor(cv2.merge([y, cr, cb]), cv2.COLOR_YCrCb2BGR)
    panel = side_by_side(caption(image, "Original"),
                         caption(equalized, "Y channel equalised"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return equalized

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
