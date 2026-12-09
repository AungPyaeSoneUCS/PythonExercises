"""Basic 49 - Sobel edges

Sobel calculates the horizontal and vertical gradients.  Combining
them gives an edge-strength image.

Run:
    python 49_sobel_edges.py
    python 49_sobel_edges.py C:/photos/your_photo.jpg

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

TITLE = "Basic 49 - Sobel edges"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    sobel_x = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    sobel_y = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    magnitude = cv2.magnitude(sobel_x, sobel_y)
    edges = cv2.normalize(magnitude, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    panel = side_by_side(caption(cv2.convertScaleAbs(sobel_x), "Sobel X"),
                         caption(cv2.convertScaleAbs(sobel_y), "Sobel Y"),
                         caption(edges, "Gradient magnitude"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return edges

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
