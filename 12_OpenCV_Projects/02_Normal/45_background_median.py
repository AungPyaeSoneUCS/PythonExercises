"""Normal 45 - Background from a median

When a small object moves across a fixed camera view, the per-pixel
median of many frames produces an empty background plate.

Run:
    python 45_background_median.py
    python 45_background_median.py C:/photos/your_photo.jpg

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

TITLE = "Normal 45 - Background from a median"


def main(path=None, show=True):
    base = sample_image(width=560, height=360)
    frames = []
    for index in range(25):
        frame = base.copy()
        x = 40 + index * 18
        cv2.circle(frame, (x, 220), 28, (40, 40, 230), -1, cv2.LINE_AA)
        frames.append(frame)
    background = np.median(np.stack(frames, axis=0), axis=0).astype(np.uint8)
    difference = cv2.absdiff(frames[-1], background)
    gray = cv2.cvtColor(difference, cv2.COLOR_BGR2GRAY)
    _, mask = cv2.threshold(gray, 30, 255, cv2.THRESH_BINARY)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for contour in contours:
        if cv2.contourArea(contour) > 300:
            x, y, w, h = cv2.boundingRect(contour)
            cv2.rectangle(frames[-1], (x, y), (x + w, y + h), (0, 255, 0), 2)
    print("moving blobs:", len([c for c in contours if cv2.contourArea(c) > 300]))
    panel = side_by_side(caption(background, "Median background"),
                         caption(frames[-1], "Last frame"),
                         caption(mask, "Foreground mask"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return mask

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
