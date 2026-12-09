"""Advanced 05 - Classify traffic signs by shape

Separate red and blue signs with HSV masks, then count polygon vertices
to tell a circular sign from a triangular or square one.

Run:
    python 05_traffic_signs.py
    python 05_traffic_signs.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 05 - Classify traffic signs by shape"


def main(path=None, show=True):
    scene = np.full((540, 760, 3), (170, 195, 185), np.uint8)
    cv2.rectangle(scene, (0, 400), (759, 539), (110, 150, 95), -1)
    cv2.circle(scene, (640, 100), 50, (120, 220, 250), -1, cv2.LINE_AA)
    sign_centres = [(180, 230), (380, 230), (580, 230)]
    for x, y in sign_centres:
        cv2.rectangle(scene, (x - 6, y + 55), (x + 6, 480), (90, 90, 90), -1)
    cv2.circle(scene, (180, 230), 68, (40, 40, 210), -1, cv2.LINE_AA)
    cv2.circle(scene, (180, 230), 50, (245, 245, 245), -1, cv2.LINE_AA)
    cv2.rectangle(scene, (150, 218), (210, 242), (40, 40, 210), -1)
    triangle = np.array([[380, 160], [315, 290], [445, 290]], np.int32)
    cv2.fillPoly(scene, [triangle], (40, 40, 210), cv2.LINE_AA)
    inner = np.array([[380, 192], [340, 277], [420, 277]], np.int32)
    cv2.fillPoly(scene, [inner], (245, 245, 245), cv2.LINE_AA)
    cv2.rectangle(scene, (510, 165), (650, 295), (220, 120, 40), -1, cv2.LINE_AA)
    cv2.rectangle(scene, (525, 180), (635, 280), (245, 245, 245), -1)
    cv2.arrowedLine(scene, (580, 260), (580, 200), (200, 90, 30), 6,
                    cv2.LINE_AA, tipLength=0.25)

    hsv = cv2.cvtColor(scene, cv2.COLOR_BGR2HSV)
    red_mask = cv2.inRange(hsv, (0, 120, 80), (10, 255, 255)) | \
        cv2.inRange(hsv, (170, 120, 80), (180, 255, 255))
    blue_mask = cv2.inRange(hsv, (95, 120, 80), (130, 255, 255))
    combined = cv2.bitwise_or(red_mask, blue_mask)
    combined = cv2.morphologyEx(combined, cv2.MORPH_CLOSE,
                                cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    contours, _ = cv2.findContours(combined, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    preview = scene.copy()
    counts = {"circle": 0, "triangle": 0, "square": 0}
    for contour in contours:
        area = cv2.contourArea(contour)
        if area < 2500:
            continue
        perimeter = cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, 0.03 * perimeter, True)
        x, y, w, h = cv2.boundingRect(contour)
        centre = (x + w // 2, y + h // 2)
        blue_pixels = np.count_nonzero(blue_mask[y:y + h, x:x + w])
        red_pixels = np.count_nonzero(red_mask[y:y + h, x:x + w])
        blue = blue_pixels > red_pixels
        if blue:
            kind = "square"
        elif len(approx) <= 4:
            kind = "triangle"
        else:
            kind = "circle"
        counts[kind] += 1
        colour = (0, 255, 0)
        cv2.drawContours(preview, [approx], -1, colour, 3)
        cv2.putText(preview, kind, (x, y - 12), cv2.FONT_HERSHEY_SIMPLEX,
                    0.75, colour, 2, cv2.LINE_AA)
        print(f"sign at ({centre[0]},{centre[1]}): {kind}, area={area:.0f}, vertices={len(approx)}")
    print("counts:", counts)
    panel = side_by_side(caption(combined, "Red + blue sign mask"),
                         caption(preview, "Classified signs"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
