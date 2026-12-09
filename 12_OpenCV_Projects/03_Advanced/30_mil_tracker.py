"""Advanced 30 - Track an object with MIL

The MIL tracker learns an object model from one rectangle and updates
it every frame, handling gradual appearance changes.

Run:
    python 30_mil_tracker.py
    python 30_mil_tracker.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 30 - Track an object with MIL"


def main(path=None, show=True):
    base = sample_image()
    tracker = cv2.TrackerMIL_create()
    first = base.copy()
    start = (46, 244, 124, 124)
    cv2.rectangle(first, start[:2], (start[0] + start[2], start[1] + start[3]),
                  (0, 0, 230), -1, cv2.LINE_AA)
    cv2.putText(first, "target", (start[0] + 8, start[1] + 76),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2, cv2.LINE_AA)
    tracker.init(first, start)
    successes = 0
    last_box = start
    for index in range(48):
        frame = base.copy()
        x = 46 + index * 11
        y = int(244 + 40 * math.sin(index * 0.16))
        cv2.rectangle(frame, (x, y), (x + 124, y + 124), (0, 0, 230), -1, cv2.LINE_AA)
        cv2.putText(frame, "target", (x + 8, y + 76), cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (255, 255, 255), 2, cv2.LINE_AA)
        ok, box = tracker.update(frame)
        if ok:
            successes += 1
            last_box = box
            bx, by, bw, bh = [int(v) for v in box]
            cv2.rectangle(frame, (bx, by), (bx + bw, by + bh), (0, 255, 0), 2)
        if index == 0:
            first_result = frame.copy()
    print("tracker success rate:", successes, "of 48 frames")
    bx, by, bw, bh = [int(v) for v in last_box]
    cv2.rectangle(frame, (bx, by), (bx + bw, by + bh), (0, 255, 0), 3)
    panel = side_by_side(caption(first_result, "Frame 1"),
                         caption(frame, "Near the end"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return frame

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
