"""Advanced 44 - Measure circles in millimetres

HoughCircles finds each circular part and its radius.  A pixel-to-mm
scale turns the measurements into real-world diameters.

Run:
    python 44_circle_measure.py
    python 44_circle_measure.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 44 - Measure circles in millimetres"


def main(path=None, show=True):
    scene = np.full((520, 720, 3), 248, np.uint8)
    truth = [(180, 240, 95), (400, 210, 70), (560, 350, 45)]
    for x, y, radius in truth:
        cv2.circle(scene, (x, y), radius, (55, 55, 55), 4, cv2.LINE_AA)
        cv2.circle(scene, (x, y), 4, (120, 120, 120), -1)
        cv2.putText(scene, f"r={radius}", (x - 30, y + radius + 26),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (90, 90, 90), 1, cv2.LINE_AA)
    pixels_per_mm = 2.0
    gray = cv2.cvtColor(scene, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (7, 7), 1.5)
    circles = cv2.HoughCircles(gray, cv2.HOUGH_GRADIENT, dp=1.2, minDist=90,
                               param1=110, param2=35, minRadius=25, maxRadius=120)
    preview = scene.copy()
    if circles is not None:
        for x, y, radius in np.round(circles[0]).astype(int):
            diameter_mm = 2 * radius / pixels_per_mm
            cv2.circle(preview, (x, y), radius, (0, 160, 0), 2, cv2.LINE_AA)
            cv2.drawMarker(preview, (x, y), (0, 0, 255), cv2.MARKER_CROSS, 20, 2)
            cv2.putText(preview, f"{diameter_mm:.1f} mm", (x - 42, y - radius - 12),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.62, (0, 120, 0), 2, cv2.LINE_AA)
            print(f"circle ({x},{y}) radius={radius}px -> {diameter_mm:.1f} mm")
    print("scale:", pixels_per_mm, "pixels per mm")
    cv2.putText(preview, f"scale = {pixels_per_mm:.1f} px/mm", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (40, 40, 40), 2, cv2.LINE_AA)
    panel = side_by_side(caption(scene, "Circles"), caption(preview, "Measured diameters"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
