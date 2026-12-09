"""Basic 01 - Load and show an image

Load an image and display it in a window.  The console reports the
pixel size and number of colour channels.

Run:
    python 01_load_and_show.py
    python 01_load_and_show.py C:/photos/your_photo.jpg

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

TITLE = "Basic 01 - Load and show an image"


def main(path=None, show=True):
    image = load_image(path)
    print(f"Loaded {image.shape[1]} x {image.shape[0]} pixels, {image.shape[2]} channels")
    if show:
        cv2.imshow(TITLE, image)
        print("Press any key in the image window to close it.")
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return image

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
