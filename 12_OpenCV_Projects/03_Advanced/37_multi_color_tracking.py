"""Advanced 37 - Track several coloured objects

Three HSV masks isolate red, green and blue balls.  Each centroid is
recorded to draw a separate trail for every object.

Run:
    python 37_multi_color_tracking.py
    python 37_multi_color_tracking.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 37 - Track several coloured objects"


def main(path=None, show=True):
    base = np.full((480, 720, 3), 238, np.uint8)
    rng = np.random.default_rng(91)
    for _ in range(90):
        x, y = int(rng.integers(0, 720)), int(rng.integers(0, 480))
        shade = int(rng.integers(170, 225))
        cv2.circle(base, (x, y), int(rng.integers(8, 28)), (shade, shade, shade), -1)
    range_map = {
        "red": [((0, 140, 100), (10, 255, 255)), ((170, 140, 100), (180, 255, 255))],
        "green": [((40, 120, 80), (85, 255, 255))],
        "blue": [((100, 130, 90), (135, 255, 255))],
    }
    colours = {"red": (0, 0, 255), "green": (0, 180, 0), "blue": (255, 60, 0)}
    trails = {name: [] for name in range_map}
    last = base
    for index in range(45):
        frame = base.copy()
        balls = {
            "red": (90 + index * 12, int(140 + 55 * math.sin(index * 0.3))),
            "green": (120 + index * 11, int(320 + 65 * math.cos(index * 0.24))),
            "blue": (620 - index * 9, int(230 + 75 * math.sin(index * 0.2))),
        }
        for name, (x, y) in balls.items():
            cv2.circle(frame, (x, y), 24, colours[name], -1, cv2.LINE_AA)
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        for name, ranges in range_map.items():
            mask = np.zeros(frame.shape[:2], np.uint8)
            for lower, upper in ranges:
                mask |= cv2.inRange(hsv, np.array(lower), np.array(upper))
            mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN,
                                    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
            moments = cv2.moments(mask)
            if moments["m00"] > 0:
                cx = int(moments["m10"] / moments["m00"])
                cy = int(moments["m01"] / moments["m00"])
                trails[name].append((cx, cy))
        for name, trail in trails.items():
            for first, second in zip(trail[:-1], trail[1:]):
                cv2.line(frame, first, second, colours[name], 3, cv2.LINE_AA)
            if trail:
                cv2.putText(frame, name, (trail[-1][0] - 16, trail[-1][1] - 32),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, colours[name], 2, cv2.LINE_AA)
        last = frame
    for name, trail in trails.items():
        print(f"{name:<5} detections: {len(trail)}")
    panel = side_by_side(caption(base, "Background"), caption(last, "Colour trails"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return last

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
