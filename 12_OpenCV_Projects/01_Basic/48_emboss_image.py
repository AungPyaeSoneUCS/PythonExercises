"""Basic 48 - Emboss with a kernel

An emboss kernel emphasises diagonal differences.  Adding 128 keeps
the result in the visible 0-255 range.

Run:
    python 48_emboss_image.py
    python 48_emboss_image.py C:/photos/your_photo.jpg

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

TITLE = "Basic 48 - Emboss with a kernel"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    kernel = np.array([[-2, -1, 0],
                       [-1, 1, 1],
                       [0, 1, 2]], np.float32)
    embossed = cv2.filter2D(gray, cv2.CV_32F, kernel)
    embossed = np.clip(embossed + 128, 0, 255).astype(np.uint8)
    panel = side_by_side(caption(gray, "Grayscale"),
                         caption(embossed, "Emboss filter"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return embossed

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
