"""Normal 29 - Scharr versus Sobel

The 3 x 3 Scharr kernel has better rotational symmetry than Sobel.
The two gradient magnitudes are shown together.

Run:
    python 29_scharr_edges.py
    python 29_scharr_edges.py C:/photos/your_photo.jpg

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

TITLE = "Normal 29 - Scharr versus Sobel"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    sobel_x = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    sobel_y = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    scharr_x = cv2.Scharr(gray, cv2.CV_32F, 1, 0)
    scharr_y = cv2.Scharr(gray, cv2.CV_32F, 0, 1)
    sobel = cv2.magnitude(sobel_x, sobel_y)
    scharr = cv2.magnitude(scharr_x, scharr_y)
    sobel_view = cv2.normalize(sobel, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    scharr_view = cv2.normalize(scharr, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    print("mean gradient Sobel/Scharr:", round(float(sobel.mean()), 2), round(float(scharr.mean()), 2))
    panel = side_by_side(caption(sobel_view, "Sobel magnitude"),
                         caption(scharr_view, "Scharr magnitude"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return scharr_view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
