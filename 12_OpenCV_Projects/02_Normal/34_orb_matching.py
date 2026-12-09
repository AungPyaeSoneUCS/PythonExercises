"""Normal 34 - Match ORB features

Detect ORB features in a picture and in a rotated, scaled copy, then
match the descriptors with a brute-force Hamming matcher.

Run:
    python 34_orb_matching.py
    python 34_orb_matching.py C:/photos/your_photo.jpg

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

TITLE = "Normal 34 - Match ORB features"


def main(path=None, show=True):
    image = load_image(path)
    small = cv2.resize(image, None, fx=0.65, fy=0.65)
    matrix = cv2.getRotationMatrix2D((small.shape[1] / 2, small.shape[0] / 2), 20, 1.0)
    transformed = cv2.warpAffine(small, matrix, (small.shape[1], small.shape[0]))
    orb = cv2.ORB_create(nfeatures=900)
    keypoints_a, descriptors_a = orb.detectAndCompute(image, None)
    keypoints_b, descriptors_b = orb.detectAndCompute(transformed, None)
    matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = sorted(matcher.match(descriptors_a, descriptors_b), key=lambda m: m.distance)
    matches = matches[:60]
    view = cv2.drawMatches(image, keypoints_a, transformed, keypoints_b, matches,
                           None, flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
    print("features:", len(keypoints_a), len(keypoints_b), " good matches:", len(matches))
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
