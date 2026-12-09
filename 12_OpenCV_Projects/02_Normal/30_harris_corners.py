"""Normal 30 - Harris corner detector

The Harris response measures how strongly a neighbourhood changes in
both directions.  High responses are corners, not straight edges.

Run:
    python 30_harris_corners.py
    python 30_harris_corners.py C:/photos/your_photo.jpg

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

TITLE = "Normal 30 - Harris corner detector"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray_float = np.float32(gray)
    response = cv2.cornerHarris(gray_float, blockSize=2, ksize=3, k=0.04)
    response = cv2.dilate(response, None)
    threshold = 0.01 * response.max()
    view = image.copy()
    view[response > threshold] = (0, 0, 255)
    print("corner pixels:", int(np.count_nonzero(response > threshold)))
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
