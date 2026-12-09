"""Basic 35 - Binary threshold

Every grey value above 127 becomes white and everything else becomes
black.  Thresholding turns a grey image into a mask.

Run:
    python 35_threshold_binary.py
    python 35_threshold_binary.py C:/photos/your_photo.jpg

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

TITLE = "Basic 35 - Binary threshold"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    value, result = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    print("Threshold used:", value)
    panel = side_by_side(caption(gray, "Grayscale"),
                         caption(result, "THRESH_BINARY at 127"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return result

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
