"""Basic 34 - Copy and paste a region

A region of interest (ROI) is a NumPy view.  Copy it, paste it into
another place and flip a second copy for a mirror effect.

Run:
    python 34_modify_roi.py
    python 34_modify_roi.py C:/photos/your_photo.jpg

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

TITLE = "Basic 34 - Copy and paste a region"


def main(path=None, show=True):
    image = load_image(path).copy()
    patch = image[60:190, 60:190].copy()
    image[300:430, 300:430] = patch
    image[300:430, 460:590] = cv2.flip(patch, 1)
    cv2.rectangle(image, (300, 300), (430, 430), (0, 255, 0), 3)
    cv2.rectangle(image, (460, 300), (590, 430), (255, 0, 255), 3)
    if show:
        cv2.imshow(TITLE, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return image

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
