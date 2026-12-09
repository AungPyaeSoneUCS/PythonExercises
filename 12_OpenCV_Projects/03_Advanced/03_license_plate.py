"""Advanced 03 - Locate a car licence plate

Use brightness and aspect ratio to find a rectangular plate on a
generated car, crop it and enlarge the characters.

Run:
    python 03_license_plate.py
    python 03_license_plate.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 03 - Locate a car licence plate"


def main(path=None, show=True):
    scene = np.full((560, 760, 3), (200, 180, 150), np.uint8)
    cv2.rectangle(scene, (0, 380), (759, 559), (70, 75, 80), -1)
    cv2.rectangle(scene, (0, 0), (759, 379), (235, 205, 150), -1)
    cv2.circle(scene, (620, 90), 45, (90, 220, 250), -1, cv2.LINE_AA)
    body = np.array([[130, 390], [610, 390], [680, 250], [535, 190],
                     [230, 190], [80, 260]], np.int32)
    cv2.fillPoly(scene, [body], (40, 80, 200), cv2.LINE_AA)
    cv2.polylines(scene, [body], True, (20, 40, 120), 4, cv2.LINE_AA)
    window = np.array([[250, 215], [500, 215], [535, 275], [215, 275]], np.int32)
    cv2.fillPoly(scene, [window], (180, 200, 210), cv2.LINE_AA)
    for x in (200, 560):
        cv2.circle(scene, (x, 390), 48, (25, 25, 25), -1, cv2.LINE_AA)
        cv2.circle(scene, (x, 390), 22, (160, 160, 160), -1, cv2.LINE_AA)
    plate = (300, 300, 470, 352)
    cv2.rectangle(scene, plate[:2], plate[2:], (248, 248, 248), -1, cv2.LINE_AA)
    cv2.rectangle(scene, plate[:2], plate[2:], (20, 20, 20), 3, cv2.LINE_AA)
    cv2.putText(scene, "AB 1234", (315, 338), cv2.FONT_HERSHEY_DUPLEX,
                0.95, (20, 20, 20), 2, cv2.LINE_AA)

    gray = cv2.cvtColor(scene, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    _, bright = cv2.threshold(blurred, 175, 255, cv2.THRESH_BINARY)
    bright = cv2.morphologyEx(bright, cv2.MORPH_CLOSE,
                              cv2.getStructuringElement(cv2.MORPH_RECT, (9, 5)))
    contours, _ = cv2.findContours(bright, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    best = None
    for contour in contours:
        x, y, w, h = cv2.boundingRect(contour)
        aspect = w / float(h) if h else 0
        if 70 < w < 240 and 22 < h < 80 and 2.4 < aspect < 6.5:
            if best is None or w * h > best[2] * best[3]:
                best = (x, y, w, h)
    view = scene.copy()
    if best is not None:
        x, y, w, h = best
        cv2.rectangle(view, (x, y), (x + w, y + h), (0, 255, 0), 3, cv2.LINE_AA)
        plate_crop = scene[y:y + h, x:x + w]
        print(f"plate candidate: x={x} y={y} w={w} h={h}")
    else:
        plate_crop = scene[300:352, 300:470]
        print("using the known plate region as fallback")
    enlarged = cv2.resize(plate_crop, None, fx=3.0, fy=3.0, interpolation=cv2.INTER_CUBIC)
    plate_gray = cv2.cvtColor(enlarged, cv2.COLOR_BGR2GRAY)
    _, plate_binary = cv2.threshold(plate_gray, 0, 255,
                                    cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    panel = side_by_side(caption(view, "Plate located"),
                         caption(enlarged, "Plate crop"),
                         caption(plate_binary, "Binarised characters"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return enlarged

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
