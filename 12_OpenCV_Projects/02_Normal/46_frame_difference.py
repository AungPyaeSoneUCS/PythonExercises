"""Normal 46 - Frame differencing

Subtract two consecutive frames to reveal moving objects.  Static
background cancels out; anything that moved leaves a bright blob.

Run:
    python 46_frame_difference.py
    python 46_frame_difference.py C:/photos/your_photo.jpg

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

TITLE = "Normal 46 - Frame differencing"


def main(path=None, show=True):
    base = sample_image(width=560, height=360)
    previous = base.copy()
    current = base.copy()
    cv2.circle(previous, (170, 200), 30, (40, 40, 230), -1, cv2.LINE_AA)
    cv2.circle(current, (230, 215), 30, (40, 40, 230), -1, cv2.LINE_AA)
    difference = cv2.absdiff(current, previous)
    gray = cv2.cvtColor(difference, cv2.COLOR_BGR2GRAY)
    _, mask = cv2.threshold(gray, 25, 255, cv2.THRESH_BINARY)
    mask = cv2.dilate(mask, np.ones((7, 7), np.uint8), iterations=2)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for contour in contours:
        if cv2.contourArea(contour) > 200:
            x, y, w, h = cv2.boundingRect(contour)
            cv2.rectangle(current, (x, y), (x + w, y + h), (0, 255, 0), 2)
            print(f"moving object box: {w} x {h}")
    panel = side_by_side(caption(previous, "Frame 1"),
                         caption(current, "Frame 2"),
                         caption(mask, "Absolute difference"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return mask

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
