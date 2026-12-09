"""Normal 12 - Top-hat transform

Top-hat keeps bright details smaller than the kernel.  Thin white
text and highlights stand out while large bright areas disappear.

Run:
    python 12_top_hat.py
    python 12_top_hat.py C:/photos/your_photo.jpg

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

TITLE = "Normal 12 - Top-hat transform"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (27, 27))
    tophat = cv2.morphologyEx(gray, cv2.MORPH_TOPHAT, kernel)
    panel = side_by_side(caption(gray, "Grayscale"),
                         caption(tophat, "Top-hat, 27 px kernel"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return tophat

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
