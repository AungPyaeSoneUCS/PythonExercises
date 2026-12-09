"""Normal 33 - ORB keypoints

ORB is a fast, patent-free alternative to SIFT.  It combines FAST
corner detection with a binary descriptor.

Run:
    python 33_orb_keypoints.py
    python 33_orb_keypoints.py C:/photos/your_photo.jpg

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

TITLE = "Normal 33 - ORB keypoints"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    orb = cv2.ORB_create(nfeatures=600)
    keypoints, descriptors = orb.detectAndCompute(gray, None)
    view = cv2.drawKeypoints(image, keypoints, None, color=(0, 255, 0),
                             flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
    print("keypoints:", len(keypoints), " descriptor shape:", descriptors.shape)
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
