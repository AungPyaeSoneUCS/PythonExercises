"""Normal 13 - Black-hat transform

Black-hat is closing minus the original image.  It highlights dark
details that are smaller than the structuring element.

Run:
    python 13_black_hat.py
    python 13_black_hat.py C:/photos/your_photo.jpg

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

TITLE = "Normal 13 - Black-hat transform"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (27, 27))
    blackhat = cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, kernel)
    panel = side_by_side(caption(gray, "Grayscale"),
                         caption(blackhat, "Black-hat, 27 px kernel"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return blackhat

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
