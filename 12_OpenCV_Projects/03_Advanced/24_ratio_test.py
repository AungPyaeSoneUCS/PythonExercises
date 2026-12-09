"""Advanced 24 - Match features with Lowe's ratio test

For every SIFT descriptor, compare the two best matches.  A match is
kept only when the best is clearly better than the second best.

Run:
    python 24_ratio_test.py
    python 24_ratio_test.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 24 - Match features with Lowe's ratio test"


def main(path=None, show=True):
    image = load_image(path)
    small = cv2.resize(image, None, fx=0.8, fy=0.8)
    matrix = cv2.getRotationMatrix2D((small.shape[1] / 2, small.shape[0] / 2), 12, 1.0)
    transformed = cv2.warpAffine(small, matrix, (small.shape[1], small.shape[0]))
    sift = cv2.SIFT_create()
    keypoints_a, descriptors_a = sift.detectAndCompute(image, None)
    keypoints_b, descriptors_b = sift.detectAndCompute(transformed, None)
    matcher = cv2.BFMatcher(cv2.NORM_L2)
    pairs = matcher.knnMatch(descriptors_a, descriptors_b, k=2)
    good = []
    for pair in pairs:
        if len(pair) == 2 and pair[0].distance < 0.75 * pair[1].distance:
            good.append(pair[0])
    good.sort(key=lambda match: match.distance)
    print("keypoints:", len(keypoints_a), len(keypoints_b),
          " ratio-test matches:", len(good))
    view = cv2.drawMatches(image, keypoints_a, transformed, keypoints_b,
                           good[:60], None, flags=0)
    cv2.putText(view, f"Lowe ratio 0.75: {len(good)} matches", (16, 28),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2, cv2.LINE_AA)
    panel = side_by_side(caption(image, "Query"), caption(transformed, "Rotated + scaled"),
                         caption(view, "Ratio-test matches"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
