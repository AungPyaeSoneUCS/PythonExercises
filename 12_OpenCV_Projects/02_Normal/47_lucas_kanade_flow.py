"""Normal 47 - Lucas-Kanade optical flow

Sparse optical flow follows a few good corners from one frame to the
next.  Arrows show how each point moved.

Run:
    python 47_lucas_kanade_flow.py
    python 47_lucas_kanade_flow.py C:/photos/your_photo.jpg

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

TITLE = "Normal 47 - Lucas-Kanade optical flow"


def main(path=None, show=True):
    image = load_image(path)
    height, width = image.shape[:2]
    shift = np.float32([[1, 0, 9], [0, 1, 6]])
    second = cv2.warpAffine(image, shift, (width, height))
    previous_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    current_gray = cv2.cvtColor(second, cv2.COLOR_BGR2GRAY)
    points = cv2.goodFeaturesToTrack(previous_gray, maxCorners=120,
                                     qualityLevel=0.01, minDistance=10)
    next_points, status, error = cv2.calcOpticalFlowPyrLK(
        previous_gray, current_gray, points, None)
    good_new = next_points[status.ravel() == 1].reshape(-1, 2)
    good_old = points[status.ravel() == 1].reshape(-1, 2)
    view = second.copy()
    for new, old in zip(good_new, good_old):
        x_new, y_new = new.ravel().astype(int)
        x_old, y_old = old.ravel().astype(int)
        cv2.arrowedLine(view, (x_old, y_old), (x_new, y_new), (0, 255, 0), 1,
                        cv2.LINE_AA, tipLength=0.3)
        cv2.circle(view, (x_new, y_new), 3, (0, 0, 255), -1)
    motion = good_new - good_old
    print("tracked points:", len(good_new))
    print("median motion dx,dy:", np.median(motion[:, 0]), np.median(motion[:, 1]))
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
