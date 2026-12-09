"""Advanced 42 - Count fingers with convexity defects

The convex hull of a hand contour has deep valleys between extended
fingers.  Counting those defects gives the number of fingers shown.

Run:
    python 42_hand_gesture.py
    python 42_hand_gesture.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 42 - Count fingers with convexity defects"


def main(path=None, show=True):
    mask = np.zeros((540, 700), np.uint8)
    cv2.ellipse(mask, (350, 335), (72, 88), 0, 0, 360, 255, -1)
    cv2.rectangle(mask, (315, 390), (385, 500), 255, -1)
    fingers = [((315, 300), (295, 145)), ((350, 292), (352, 112)),
               ((385, 300), (415, 135)), ((415, 330), (462, 205)),
               ((288, 360), (205, 300))]
    for base, tip in fingers:
        cv2.line(mask, base, tip, 255, 34, cv2.LINE_AA)
        cv2.circle(mask, tip, 18, 255, -1, cv2.LINE_AA)
    scene = np.full((540, 700, 3), (240, 240, 245), np.uint8)
    scene[mask > 0] = (155, 185, 220)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    hand = max(contours, key=cv2.contourArea)
    hull_indices = cv2.convexHull(hand, returnPoints=False)
    defects = cv2.convexityDefects(hand, hull_indices)
    hull = cv2.convexHull(hand)
    preview = scene.copy()
    cv2.drawContours(preview, [hull], -1, (0, 200, 0), 2, cv2.LINE_AA)
    cv2.drawContours(preview, [hand], -1, (200, 120, 60), 2, cv2.LINE_AA)
    deep = 0
    if defects is not None:
        rows = defects.reshape(-1, 4)
        for start, end, far, depth in rows:
            depth_pixels = depth / 256.0
            if depth_pixels < 26:
                continue
            start_point = tuple(hand[start][0])
            end_point = tuple(hand[end][0])
            far_point = tuple(hand[far][0])
            cv2.line(preview, start_point, far_point, (0, 0, 255), 2, cv2.LINE_AA)
            cv2.line(preview, end_point, far_point, (0, 0, 255), 2, cv2.LINE_AA)
            cv2.circle(preview, far_point, 7, (255, 0, 0), -1, cv2.LINE_AA)
            cv2.putText(preview, f"{depth_pixels:.0f}", (far_point[0] + 8, far_point[1]),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 180), 1, cv2.LINE_AA)
            deep += 1
    fingers_shown = deep + 1 if deep else 0
    print("deep defects:", deep, " fingers shown:", fingers_shown)
    cv2.putText(preview, f"fingers: {fingers_shown}", (20, 42), cv2.FONT_HERSHEY_DUPLEX,
                1.0, (30, 30, 30), 2, cv2.LINE_AA)
    panel = side_by_side(caption(mask, "Synthetic hand mask"),
                         caption(preview, "Hull + defects"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
