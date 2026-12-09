"""Basic 04 - Convert to grayscale

Remove the colour information with cv2.cvtColor and compare the two
images side by side.

Run:
    python 04_to_grayscale.py
    python 04_to_grayscale.py C:/photos/your_photo.jpg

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

TITLE = "Basic 04 - Convert to grayscale"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    print("Colour shape:", image.shape, " grey shape:", gray.shape)
    panel = side_by_side(caption(image, "BGR colour"), caption(gray, "Grayscale"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return gray

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
