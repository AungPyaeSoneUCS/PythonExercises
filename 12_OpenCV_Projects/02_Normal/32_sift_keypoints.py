"""Normal 32 - SIFT keypoints

SIFT finds scale-invariant keypoints and describes each one with a
128-number vector.  Circles show position, scale and orientation.

Run:
    python 32_sift_keypoints.py
    python 32_sift_keypoints.py C:/photos/your_photo.jpg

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

TITLE = "Normal 32 - SIFT keypoints"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    sift = cv2.SIFT_create()
    keypoints, descriptors = sift.detectAndCompute(gray, None)
    view = cv2.drawKeypoints(image, keypoints, None,
                             flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
    print("keypoints:", len(keypoints), " descriptor shape:", descriptors.shape)
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
