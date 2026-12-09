"""Advanced 32 - Track with Mean Shift

MeanShift climbs the backprojection peak to follow an object.  Unlike
CamShift its window keeps a fixed size.

Run:
    python 32_meanshift_tracking.py
    python 32_meanshift_tracking.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 32 - Track with Mean Shift"


def main(path=None, show=True):
    base = sample_image()
    first = base.copy()
    ball = (90, 300, 28)
    cv2.circle(first, ball[:2], ball[2], (220, 30, 220), -1, cv2.LINE_AA)
    first_hsv = cv2.cvtColor(first, cv2.COLOR_BGR2HSV)
    roi = first_hsv[ball[1] - 45:ball[1] + 45, ball[0] - 45:ball[0] + 45]
    histogram = cv2.calcHist([roi], [0, 1], None, [30, 32], [0, 180, 0, 256])
    cv2.normalize(histogram, histogram, 0, 255, cv2.NORM_MINMAX)
    window = (ball[0] - 38, ball[1] - 38, 76, 76)
    last = first
    for index in range(40):
        frame = base.copy()
        x = 90 + index * 14
        y = int(300 + 70 * math.cos(index * 0.25))
        cv2.circle(frame, (x, y), 28, (220, 30, 220), -1, cv2.LINE_AA)
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        back = cv2.calcBackProject([hsv], [0, 1], histogram, [0, 180, 0, 256], 1)
        iterations, window = cv2.meanShift(
            back, window, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_COUNT, 10, 1))
        x, y, w, h = window
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2, cv2.LINE_AA)
        cv2.putText(frame, f"iterations {iterations}", (12, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2, cv2.LINE_AA)
        last = frame
    print("final MeanShift window:", window)
    panel = side_by_side(caption(first, "First frame"), caption(last, "Last frame"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return last

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
