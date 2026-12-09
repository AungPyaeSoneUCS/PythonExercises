"""Basic 26 - Crop a region

NumPy slicing crops an image: image[y1:y2, x1:x2].  The chosen area
is outlined on the original for comparison.

Run:
    python 26_crop_region.py
    python 26_crop_region.py C:/photos/your_photo.jpg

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

TITLE = "Basic 26 - Crop a region"


def main(path=None, show=True):
    image = load_image(path)
    height, width = image.shape[:2]
    x, y = width // 4, height // 4
    w, h = width // 2, height // 2
    crop = image[y:y + h, x:x + w].copy()
    preview = image.copy()
    cv2.rectangle(preview, (x, y), (x + w, y + h), (0, 255, 0), 4)
    print(f"Cropped {w} x {h} pixels from ({x}, {y})")
    panel = side_by_side(caption(preview, "Region to crop"),
                         caption(crop, "Cropped result"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return crop

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
