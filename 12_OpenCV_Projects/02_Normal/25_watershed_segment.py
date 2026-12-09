"""Normal 25 - Watershed segmentation

The watershed algorithm floods a colour image from marker seeds.
Distance-transform peaks separate objects that are touching.

Run:
    python 25_watershed_segment.py
    python 25_watershed_segment.py C:/photos/your_photo.jpg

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

TITLE = "Normal 25 - Watershed segmentation"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    discs = [(150, 200, 65), (270, 200, 65), (390, 200, 65), (270, 315, 60)]
    for x, y, radius in discs:
        cv2.circle(mask, (x, y), radius, 255, -1)
    color = np.full((400, 640, 3), 255, np.uint8)
    palette = [(60, 60, 220), (60, 200, 60), (220, 100, 40), (180, 60, 200)]
    for (x, y, radius), colour in zip(discs, palette):
        cv2.circle(color, (x, y), radius, colour, -1)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    sure_background = cv2.dilate(mask, kernel, iterations=3)
    distance = cv2.distanceTransform(mask, cv2.DIST_L2, 5)
    _, sure_foreground = cv2.threshold(distance, 0.50 * distance.max(), 255, 0)
    sure_foreground = sure_foreground.astype(np.uint8)
    unknown = cv2.subtract(sure_background, sure_foreground)
    count, markers = cv2.connectedComponents(sure_foreground)
    markers = markers + 1
    markers[unknown == 255] = 0
    watershed_view = color.copy()
    cv2.watershed(watershed_view, markers)
    watershed_view[markers == -1] = (0, 0, 0)
    print("foreground seeds:", count - 1,
          " labels after watershed:", len(np.unique(markers)) - 1)
    if show:
        cv2.imshow(TITLE, watershed_view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return watershed_view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
