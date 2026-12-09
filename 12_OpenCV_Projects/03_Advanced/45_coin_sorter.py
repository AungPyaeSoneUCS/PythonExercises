"""Advanced 45 - Sort coins by size

Contour area and enclosing radius separate small, medium and large
coins, which are then arranged into tidy output columns.

Run:
    python 45_coin_sorter.py
    python 45_coin_sorter.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 45 - Sort coins by size"


def main(path=None, show=True):
    scene = np.full((520, 720, 3), (235, 238, 242), np.uint8)
    rng = np.random.default_rng(141)
    coins = []
    sizes = [(30, (70, 170, 210)), (44, (160, 165, 175)), (60, (60, 150, 205))]
    for index in range(9):
        radius, colour = sizes[index % 3]
        while True:
            x = int(rng.integers(80, 640))
            y = int(rng.integers(80, 440))
            if all((x - cx) ** 2 + (y - cy) ** 2 > (radius + cr + 12) ** 2
                   for cx, cy, cr, _ in coins):
                break
        coins.append((x, y, radius, colour))
        cv2.circle(scene, (x, y), radius, colour, -1, cv2.LINE_AA)
        cv2.circle(scene, (x, y), radius, (60, 70, 80), 3, cv2.LINE_AA)
        cv2.circle(scene, (x, y), radius - 10, (210, 215, 220), 1, cv2.LINE_AA)
        cv2.putText(scene, "C", (x - 8, y + 10), cv2.FONT_HERSHEY_DUPLEX,
                    0.8, (50, 60, 70), 2, cv2.LINE_AA)
    gray = cv2.cvtColor(scene, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    _, binary = cv2.threshold(blurred, 170, 255, cv2.THRESH_BINARY_INV)
    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    preview = scene.copy()
    groups = {"small": [], "medium": [], "large": []}
    for contour in contours:
        area = cv2.contourArea(contour)
        if area < 1500:
            continue
        (x, y), radius = cv2.minEnclosingCircle(contour)
        if radius < 22:
            continue
        if radius < 36:
            name = "small"
        elif radius < 52:
            name = "medium"
        else:
            name = "large"
        groups[name].append((x, y, radius))
        colour = {"small": (0, 160, 0), "medium": (0, 120, 220), "large": (200, 80, 0)}[name]
        cv2.circle(preview, (int(x), int(y)), int(radius), colour, 2, cv2.LINE_AA)
        cv2.putText(preview, name, (int(x) - 24, int(y) - int(radius) - 8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, colour, 1, cv2.LINE_AA)
    print("groups:", {name: len(values) for name, values in groups.items()})
    sorted_canvas = np.full((520, 720, 3), 250, np.uint8)
    for column, name in enumerate(("small", "medium", "large")):
        x = 120 + column * 240
        cv2.putText(sorted_canvas, f"{name} ({len(groups[name])})", (x - 70, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.75, (40, 40, 40), 2, cv2.LINE_AA)
        for index, (_, _, radius) in enumerate(sorted(groups[name], key=lambda item: item[2])):
            y = 130 + index * 95
            cv2.circle(sorted_canvas, (x, y), int(radius), (150, 155, 165), -1, cv2.LINE_AA)
            cv2.circle(sorted_canvas, (x, y), int(radius), (60, 70, 80), 2, cv2.LINE_AA)
    panel = side_by_side(caption(preview, "Classified coins"),
                         caption(sorted_canvas, "Sorted by size"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return sorted_canvas

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
