"""Advanced 28 - Track points through a sequence

Detect good corners once, then follow them through twelve frames with
Lucas-Kanade flow.  The trails show how each point moved.

Run:
    python 28_lk_point_tracking.py
    python 28_lk_point_tracking.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 28 - Track points through a sequence"


def main(path=None, show=True):
    image = load_image(path)
    height, width = image.shape[:2]
    frames = []
    for index in range(12):
        matrix = np.float32([[1, 0, 4.0 * index], [0, 1, 2.0 * index]])
        frames.append(cv2.warpAffine(image, matrix, (width, height)))
    previous_gray = cv2.cvtColor(frames[0], cv2.COLOR_BGR2GRAY)
    points = cv2.goodFeaturesToTrack(previous_gray, maxCorners=60,
                                     qualityLevel=0.02, minDistance=14)
    trails = [[point.ravel().copy()] for point in points]
    active = np.ones(len(points), bool)
    for index in range(1, len(frames)):
        current_gray = cv2.cvtColor(frames[index], cv2.COLOR_BGR2GRAY)
        next_points, status, error = cv2.calcOpticalFlowPyrLK(
            previous_gray, current_gray, points, None)
        status = status.ravel().astype(bool)
        points = next_points
        for track, point, ok in zip(trails, next_points.reshape(-1, 2), status):
            if ok:
                track.append(point.copy())
        active &= status
        previous_gray = current_gray
    final = frames[-1].copy()
    colours = [(0, 0, 255), (0, 255, 0), (255, 120, 0), (255, 0, 255),
               (0, 255, 255), (255, 255, 0)]
    for track_index, track in enumerate(trails):
        if len(track) < 2:
            continue
        colour = colours[track_index % len(colours)]
        for first, second in zip(track[:-1], track[1:]):
            cv2.line(final, tuple(first.astype(int)), tuple(second.astype(int)),
                     colour, 1, cv2.LINE_AA)
        cv2.circle(final, tuple(track[-1].astype(int)), 4, colour, -1, cv2.LINE_AA)
    print("initial corners:", len(trails), " still tracked at the end:", int(active.sum()))
    panels = [caption(frames[0], "Frame 1"), caption(frames[5], "Frame 6"),
              caption(final, "Frame 12 with trails")]
    panel = side_by_side(*panels)
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return final

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
