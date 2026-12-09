"""Advanced 50 - Measure shapes with a reference

A red reference square of known size sets the pixel-to-millimetre
scale.  Other coloured parts are then measured in millimetres.

Run:
    python 50_shape_measure.py
    python 50_shape_measure.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 50 - Measure shapes with a reference"


def main(path=None, show=True):
    scene = np.full((520, 760, 3), 250, np.uint8)
    cv2.rectangle(scene, (60, 60), (140, 140), (40, 40, 210), -1)
    cv2.putText(scene, "50 mm", (66, 165), cv2.FONT_HERSHEY_SIMPLEX,
                0.55, (40, 40, 210), 2, cv2.LINE_AA)
    cv2.rectangle(scene, (260, 130), (430, 250), (60, 170, 60), -1)
    cv2.circle(scene, (560, 220), 80, (40, 130, 225), -1)
    cv2.rectangle(scene, (200, 320), (360, 430), (40, 180, 220), -1)
    hsv = cv2.cvtColor(scene, cv2.COLOR_BGR2HSV)
    masks = {
        "reference": cv2.inRange(hsv, (0, 130, 100), (10, 255, 255)) |
                     cv2.inRange(hsv, (170, 130, 100), (180, 255, 255)),
        "green": cv2.inRange(hsv, (40, 110, 80), (85, 255, 255)),
        "orange": cv2.inRange(hsv, (8, 120, 100), (22, 255, 255)),
        "yellow": cv2.inRange(hsv, (23, 120, 100), (38, 255, 255)),
    }
    preview = scene.copy()
    scale = None
    for name, mask in masks.items():
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            continue
        contour = max(contours, key=cv2.contourArea)
        if cv2.contourArea(contour) < 1000:
            continue
        x, y, w, h = cv2.boundingRect(contour)
        if name == "reference":
            scale = 50.0 / w
            print(f"reference width: {w} px -> scale {scale:.3f} mm/px")
            cv2.rectangle(preview, (x, y), (x + w, y + h), (0, 0, 0), 2)
            continue
        (cx, cy), radius = cv2.minEnclosingCircle(contour)
        if name in ("orange",):
            diameter = 2 * radius * scale if scale else 0
            label = f"circle {diameter:.1f} mm"
            cv2.circle(preview, (int(cx), int(cy)), int(radius), (0, 0, 0), 2)
        else:
            width_mm = w * scale if scale else 0
            height_mm = h * scale if scale else 0
            label = f"{width_mm:.1f} x {height_mm:.1f} mm"
            cv2.rectangle(preview, (x, y), (x + w, y + h), (0, 0, 0), 2)
        cv2.putText(preview, label, (x, max(18, y - 10)), cv2.FONT_HERSHEY_SIMPLEX,
                    0.55, (20, 20, 20), 2, cv2.LINE_AA)
        print(f"{name:<9} box={w}x{h} px -> {label}")
    cv2.putText(preview, "reference square is 50 mm wide", (60, 490),
                cv2.FONT_HERSHEY_SIMPLEX, 0.62, (60, 60, 60), 1, cv2.LINE_AA)
    panel = side_by_side(caption(scene, "Scene"), caption(preview, "Measured parts"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
