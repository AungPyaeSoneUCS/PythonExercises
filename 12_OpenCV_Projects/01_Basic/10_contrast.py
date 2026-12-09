"""Basic 10 - Change contrast

Multiply every pixel by a factor (alpha).  Values above 1 stretch
the contrast, values below 1 flatten it.

Run:
    python 10_contrast.py
    python 10_contrast.py C:/photos/your_photo.jpg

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

TITLE = "Basic 10 - Change contrast"


def main(path=None, show=True):
    image = load_image(path)
    low = cv2.convertScaleAbs(image, alpha=0.55, beta=0)
    high = cv2.convertScaleAbs(image, alpha=1.8, beta=-60)
    panel = side_by_side(caption(low, "alpha = 0.55"),
                         caption(image, "alpha = 1.0"),
                         caption(high, "alpha = 1.8"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return high

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
