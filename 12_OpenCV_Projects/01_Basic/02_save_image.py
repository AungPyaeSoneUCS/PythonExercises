"""Basic 02 - Save an image to disk

Read an image and write a copy into the output folder using cv2.imwrite.

Run:
    python 02_save_image.py
    python 02_save_image.py C:/photos/your_photo.jpg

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

TITLE = "Basic 02 - Save an image to disk"


def main(path=None, show=True):
    image = load_image(path)
    saved = save_output("basic_saved_image.jpg", image)
    print("Copy written to:", saved)
    if show:
        cv2.imshow(TITLE, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return image

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
