"""Normal 27 - Sobel gradients

Sobel gives the horizontal and vertical derivative of brightness.
The magnitude shows all edges; the angle shows their direction.

Run:
    python 27_sobel_gradients.py
    python 27_sobel_gradients.py C:/photos/your_photo.jpg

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

TITLE = "Normal 27 - Sobel gradients"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    sobel_x = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    sobel_y = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    magnitude, angle = cv2.cartToPolar(sobel_x, sobel_y)
    edge_view = cv2.normalize(magnitude, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    angle_view = cv2.normalize(angle, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    print("max gradient:", round(float(magnitude.max()), 1))
    panel = side_by_side(caption(cv2.convertScaleAbs(sobel_x), "Sobel X"),
                         caption(cv2.convertScaleAbs(sobel_y), "Sobel Y"),
                         caption(edge_view, "Magnitude"),
                         caption(angle_view, "Direction"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return edge_view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
