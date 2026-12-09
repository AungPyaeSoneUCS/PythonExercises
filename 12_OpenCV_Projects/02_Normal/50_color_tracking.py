"""Normal 50 - Track a coloured ball

Threshold the red ball in HSV, find its centre with image moments and
draw the path it took across the frames.

Run:
    python 50_color_tracking.py
    python 50_color_tracking.py C:/photos/your_photo.jpg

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

TITLE = "Normal 50 - Track a coloured ball"


def main(path=None, show=True):
    trail = []
    last = None
    for index in range(36):
        frame = sample_image()
        x = int(80 + index * 16)
        y = int(280 + 90 * math.sin(index * 0.35))
        cv2.circle(frame, (x, y), 26, (30, 30, 230), -1, cv2.LINE_AA)
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, (0, 110, 90), (10, 255, 255)) | \
            cv2.inRange(hsv, (170, 110, 90), (180, 255, 255))
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        moment = cv2.moments(mask)
        if moment["m00"] > 0:
            cx = int(moment["m10"] / moment["m00"])
            cy = int(moment["m01"] / moment["m00"])
            trail.append((cx, cy))
        for i in range(1, len(trail)):
            cv2.line(frame, trail[i - 1], trail[i], (0, 255, 0), 3, cv2.LINE_AA)
        if trail:
            cv2.circle(frame, trail[-1], 32, (255, 255, 0), 2, cv2.LINE_AA)
        if show:
            cv2.imshow(TITLE, frame)
            cv2.waitKey(25)
        last = frame
    print("frames with detection:", len(trail))
    if show:
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return last

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
