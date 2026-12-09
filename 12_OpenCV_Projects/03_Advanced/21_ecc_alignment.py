"""Advanced 21 - Align frames with ECC

findTransformECC searches for the warp that maximises correlation
between two images.  The recovered matrix removes a camera shift.

Run:
    python 21_ecc_alignment.py
    python 21_ecc_alignment.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 21 - Align frames with ECC"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    shift = np.float32([[1, 0, 6], [0, 1, 5]])
    moved = cv2.warpAffine(gray, shift, (gray.shape[1], gray.shape[0]))
    warp = np.eye(2, 3, dtype=np.float32)
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_COUNT, 100, 1e-6)
    correlation, warp = cv2.findTransformECC(gray, moved, warp,
                                             cv2.MOTION_EUCLIDEAN, criteria)
    aligned = cv2.warpAffine(moved, warp, (gray.shape[1], gray.shape[0]),
                             flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP,
                             borderMode=cv2.BORDER_REPLICATE)
    difference = cv2.absdiff(gray, aligned)
    difference = cv2.normalize(difference, None, 0, 255, cv2.NORM_MINMAX)
    print("ECC correlation:", round(float(correlation), 4))
    print("estimated warp:\n", np.round(warp, 2))
    print("mean absolute error before:", round(float(cv2.absdiff(gray, moved).mean()), 2),
          " after:", round(float(cv2.absdiff(gray, aligned).mean()), 2))
    panel = side_by_side(caption(gray, "Template"),
                         caption(moved, "Shifted input"),
                         caption(aligned, "ECC aligned"),
                         caption(difference, "Difference after alignment"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return aligned

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
