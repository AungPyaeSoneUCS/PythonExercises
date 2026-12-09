"""Basic 07 - Convert BGR to RGB

OpenCV stores colours as BGR while most other libraries use RGB.
Convert the order and see why displaying the RGB array looks wrong.

Run:
    python 07_bgr_to_rgb.py
    python 07_bgr_to_rgb.py C:/photos/your_photo.jpg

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

TITLE = "Basic 07 - Convert BGR to RGB"


def main(path=None, show=True):
    image = load_image(path)
    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    panel = side_by_side(caption(image, "BGR array shown by OpenCV"),
                         caption(rgb, "RGB array shown as if it were BGR"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return rgb

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
