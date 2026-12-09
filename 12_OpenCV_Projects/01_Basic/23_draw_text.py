"""Basic 23 - Draw text

cv2.putText writes text with Hershey fonts.  This project shows
several fonts, scales and colours.

Run:
    python 23_draw_text.py
    python 23_draw_text.py C:/photos/your_photo.jpg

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

TITLE = "Basic 23 - Draw text"


def main(path=None, show=True):
    image = load_image(path).copy()
    cv2.putText(image, "OpenCV text", (40, 80), cv2.FONT_HERSHEY_SIMPLEX,
                1.4, (0, 0, 0), 8, cv2.LINE_AA)
    cv2.putText(image, "OpenCV text", (40, 80), cv2.FONT_HERSHEY_SIMPLEX,
                1.4, (255, 255, 255), 3, cv2.LINE_AA)
    cv2.putText(image, "DUPLEX font", (40, 170), cv2.FONT_HERSHEY_DUPLEX,
                1.1, (0, 255, 255), 3, cv2.LINE_AA)
    cv2.putText(image, "ITALIC font", (40, 250), cv2.FONT_HERSHEY_COMPLEX,
                1.1, (255, 200, 0), 3, cv2.LINE_AA)
    cv2.putText(image, "small", (40, 330), cv2.FONT_HERSHEY_PLAIN,
                2.0, (0, 0, 255), 2, cv2.LINE_AA)
    if show:
        cv2.imshow(TITLE, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return image

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
