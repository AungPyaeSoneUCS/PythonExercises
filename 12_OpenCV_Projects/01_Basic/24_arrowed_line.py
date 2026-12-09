"""Basic 24 - Draw arrowed lines

cv2.arrowedLine adds an arrow head to a line.  The tipLength argument
controls the size of the head.

Run:
    python 24_arrowed_line.py
    python 24_arrowed_line.py C:/photos/your_photo.jpg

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

TITLE = "Basic 24 - Draw arrowed lines"


def main(path=None, show=True):
    image = load_image(path).copy()
    cv2.arrowedLine(image, (80, 450), (320, 120), (0, 0, 255), 6,
                    cv2.LINE_AA, tipLength=0.08)
    cv2.arrowedLine(image, (340, 450), (520, 150), (0, 255, 0), 6,
                    cv2.LINE_AA, tipLength=0.15)
    cv2.arrowedLine(image, (540, 450), (680, 180), (255, 255, 0), 6,
                    cv2.LINE_AA, tipLength=0.25)
    if show:
        cv2.imshow(TITLE, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return image

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
