"""Advanced 31 - Track a ball with CamShift

CamShift adapts the search window to the object's size using a colour
histogram.  The ellipse follows a ball bouncing across the frame.

Run:
    python 31_camshift_tracking.py
    python 31_camshift_tracking.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 31 - Track a ball with CamShift"


def main(path=None, show=True):
    base = sample_image()
    first = base.copy()
    ball = (100, 270, 26)
    cv2.circle(first, ball[:2], ball[2], (220, 30, 220), -1, cv2.LINE_AA)
    first_hsv = cv2.cvtColor(first, cv2.COLOR_BGR2HSV)
    roi = first_hsv[ball[1] - 40:ball[1] + 40, ball[0] - 40:ball[0] + 40]
    histogram = cv2.calcHist([roi], [0, 1], None, [30, 32], [0, 180, 0, 256])
    cv2.normalize(histogram, histogram, 0, 255, cv2.NORM_MINMAX)
    window = (ball[0] - 34, ball[1] - 34, 68, 68)
    last = first
    for index in range(40):
        frame = base.copy()
        x = 100 + index * 15
        y = int(270 + 95 * math.sin(index * 0.30))
        cv2.circle(frame, (x, y), 26, (220, 30, 220), -1, cv2.LINE_AA)
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        back = cv2.calcBackProject([hsv], [0, 1], histogram, [0, 180, 0, 256], 1)
        rotated, window = cv2.CamShift(back, window,
                                       (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_COUNT,
                                        10, 1))
        ellipse = cv2.boxPoints(rotated).astype(np.int32)
        cv2.polylines(frame, [ellipse], True, (0, 255, 0), 2, cv2.LINE_AA)
        (cx, cy), (w, h), angle = rotated
        cv2.ellipse(frame, rotated, (0, 255, 255), 2, cv2.LINE_AA)
        cv2.putText(frame, f"window {int(w)} x {int(h)}", (12, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2, cv2.LINE_AA)
        last = frame
    print("final CamShift window:", tuple(int(v) for v in window))
    panel = side_by_side(caption(first, "First frame"), caption(last, "Last frame"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return last

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
