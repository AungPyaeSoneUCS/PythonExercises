"""Normal 06 - Histogram backprojection

Build a colour histogram from the sun region, then ask every pixel
how well it matches that histogram.  The result is a probability mask.

Run:
    python 06_histogram_backprojection.py
    python 06_histogram_backprojection.py C:/photos/your_photo.jpg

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

TITLE = "Normal 06 - Histogram backprojection"


def main(path=None, show=True):
    image = load_image(path)
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    height, width = image.shape[:2]
    roi = hsv[int(height * 0.06):int(height * 0.30),
              int(width * 0.70):int(width * 0.92)]
    histogram = cv2.calcHist([roi], [0, 1], None, [32, 32], [0, 180, 0, 256])
    cv2.normalize(histogram, histogram, 0, 255, cv2.NORM_MINMAX)
    back = cv2.calcBackProject([hsv], [0, 1], histogram, [0, 180, 0, 256], 1)
    back = cv2.medianBlur(back, 5)
    masked = cv2.bitwise_and(image, image, mask=back)
    heat = cv2.applyColorMap(back, cv2.COLORMAP_JET)
    panel = side_by_side(caption(image, "Original"),
                         caption(heat, "Backprojection"),
                         caption(masked, "Matched colours"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return masked

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
