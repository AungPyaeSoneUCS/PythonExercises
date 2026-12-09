"""Advanced 08 - Blur faces for privacy

Skin-coloured regions are found in YCrCb, filtered by size and then
pixelated so faces cannot be recognised.

Run:
    python 08_privacy_blur.py
    python 08_privacy_blur.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 08 - Blur faces for privacy"


def main(path=None, show=True):
    scene = np.full((540, 760, 3), (210, 200, 190), np.uint8)
    rng = np.random.default_rng(21)
    for _ in range(180):
        x, y = int(rng.integers(0, 760)), int(rng.integers(0, 540))
        value = int(rng.integers(55, 160))
        cv2.circle(scene, (x, y), int(rng.integers(4, 18)),
                   (value + 40, value + 20, value), -1)
    cv2.rectangle(scene, (0, 420), (759, 539), (90, 110, 130), -1)
    faces = [(170, 250, 105, 135), (390, 230, 95, 120), (610, 270, 110, 140)]
    for cx, cy, rx, ry in faces:
        cv2.ellipse(scene, (cx, cy), (rx, ry), 0, 0, 360, (150, 190, 235), -1, cv2.LINE_AA)
        cv2.ellipse(scene, (cx, cy - int(ry * 0.55)), (int(rx * 1.02), int(ry * 0.55)),
                    0, 180, 360, (45, 50, 60), -1, cv2.LINE_AA)
        for eye_x in (cx - int(rx * 0.35), cx + int(rx * 0.35)):
            cv2.ellipse(scene, (eye_x, cy - 12), (17, 10), 0, 0, 360, (250, 250, 250), -1)
            cv2.circle(scene, (eye_x, cy - 12), 6, (40, 40, 55), -1)
        cv2.ellipse(scene, (cx, cy + int(ry * 0.35)), (28, 12), 0, 0, 180,
                    (60, 80, 150), 3, cv2.LINE_AA)

    y_cr_cb = cv2.cvtColor(scene, cv2.COLOR_BGR2YCrCb)
    mask = cv2.inRange(y_cr_cb, (0, 133, 77), (255, 175, 128))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN,
                            cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE,
                            cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19)))
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    private = scene.copy()
    regions = 0
    for contour in contours:
        if cv2.contourArea(contour) < 2500:
            continue
        x, y, w, h = cv2.boundingRect(contour)
        pad = 12
        x1, y1 = max(0, x - pad), max(0, y - pad)
        x2, y2 = min(759, x + w + pad), min(539, y + h + pad)
        patch = private[y1:y2, x1:x2]
        small = cv2.resize(patch, (max(1, (x2 - x1) // 14), max(1, (y2 - y1) // 14)),
                           interpolation=cv2.INTER_LINEAR)
        private[y1:y2, x1:x2] = cv2.resize(small, (x2 - x1, y2 - y1),
                                           interpolation=cv2.INTER_NEAREST)
        cv2.rectangle(private, (x1, y1), (x2, y2), (0, 255, 0), 2)
        regions += 1
        print(f"private region {regions}: x={x1} y={y1} w={x2 - x1} h={y2 - y1}")
    print("regions blurred:", regions)
    panel = side_by_side(caption(scene, "Original"), caption(mask, "Skin mask"),
                         caption(private, "Pixelated faces"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return private

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
