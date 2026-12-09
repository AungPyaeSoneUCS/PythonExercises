"""Advanced 29 - Stabilise a shaking video

Phase correlation estimates the translation between consecutive
frames.  Accumulating and removing that motion smooths the camera shake.

Run:
    python 29_video_stabilization.py
    python 29_video_stabilization.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 29 - Stabilise a shaking video"


def main(path=None, show=True):
    base = cv2.resize(load_image(path), (480, 360))
    rng = np.random.default_rng(71)
    jitter = np.cumsum(rng.normal(0, 2.4, (24, 2)), axis=0)
    frames = []
    for index in range(24):
        dx, dy = jitter[index]
        matrix = np.float32([[1, 0, dx], [0, 1, dy]])
        frames.append(cv2.warpAffine(base, matrix, (480, 360),
                                     borderMode=cv2.BORDER_REFLECT))
    previous = cv2.cvtColor(frames[0], cv2.COLOR_BGR2GRAY).astype(np.float32)
    cumulative = np.zeros(2, np.float64)
    positions = [cumulative.copy()]
    for index in range(1, len(frames)):
        current = cv2.cvtColor(frames[index], cv2.COLOR_BGR2GRAY).astype(np.float32)
        shift, response = cv2.phaseCorrelate(previous, current)
        cumulative += np.array(shift)
        positions.append(cumulative.copy())
        previous = current
    stabilized = []
    for frame, position in zip(frames, positions):
        matrix = np.float32([[1, 0, -position[0]], [0, 1, -position[1]]])
        stabilized.append(cv2.warpAffine(frame, matrix, (480, 360),
                                         borderMode=cv2.BORDER_REPLICATE))
    raw_range = np.ptp(np.array(positions), axis=0)
    print("estimated drift range x, y:", np.round(raw_range, 1))
    plot = np.full((260, 480, 3), 250, np.uint8)
    for index in range(1, len(positions)):
        p1 = positions[index - 1]
        p2 = positions[index]
        cv2.line(plot, (int(240 + p1[0]), int(130 + p1[1])),
                 (int(240 + p2[0]), int(130 + p2[1])), (0, 0, 220), 2, cv2.LINE_AA)
    cv2.putText(plot, "estimated camera path", (14, 24), cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (30, 30, 30), 1, cv2.LINE_AA)
    panel = side_by_side(caption(frames[-1], "Shaky frame"),
                         caption(stabilized[-1], "Stabilised frame"),
                         caption(plot, "Motion path"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return stabilized[-1]

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
