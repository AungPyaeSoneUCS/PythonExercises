"""Normal 31 - Shi-Tomasi corners

goodFeaturesToTrack is the corner detector used by many trackers.
It returns the strongest, well-separated corner points.

Run:
    python 31_shi_tomasi_corners.py
    python 31_shi_tomasi_corners.py C:/photos/your_photo.jpg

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

TITLE = "Normal 31 - Shi-Tomasi corners"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    corners = cv2.goodFeaturesToTrack(gray, maxCorners=80,
                                      qualityLevel=0.01, minDistance=12)
    view = image.copy()
    if corners is not None:
        for point in corners:
            x, y = point.ravel().astype(int)
            cv2.circle(view, (x, y), 5, (0, 255, 0), -1, cv2.LINE_AA)
            cv2.circle(view, (x, y), 8, (0, 0, 0), 1, cv2.LINE_AA)
    print("corners kept:", 0 if corners is None else len(corners))
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
