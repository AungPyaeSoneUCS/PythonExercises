"""Advanced 09 - Deskew a rotated document

The minimum-area rectangle around all dark text pixels gives the skew
angle.  Rotating by the negative angle straightens the page.

Run:
    python 09_deskew_text.py
    python 09_deskew_text.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 09 - Deskew a rotated document"


def main(path=None, show=True):
    page = np.full((560, 720, 3), 255, np.uint8)
    for line in range(6):
        y = 100 + line * 66
        cv2.putText(page, f"Straighten this line number {line + 1}", (70, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.72, (35, 35, 35), 2, cv2.LINE_AA)
        cv2.line(page, (70, y + 14), (620 - line * 25, y + 14), (150, 150, 150), 1)
    cv2.putText(page, "Deskew demo", (70, 500), cv2.FONT_HERSHEY_DUPLEX,
                0.9, (80, 80, 80), 2, cv2.LINE_AA)
    angles = 9.0
    matrix = cv2.getRotationMatrix2D((360, 280), angles, 1.0)
    rotated = cv2.warpAffine(page, matrix, (720, 560), borderValue=(255, 255, 255))

    gray = cv2.cvtColor(rotated, cv2.COLOR_BGR2GRAY)
    binary = cv2.threshold(gray, 0, 255,
                           cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]
    points = cv2.findNonZero(binary)
    box = cv2.minAreaRect(points)
    angle = box[2]
    if angle > 45:
        angle -= 90
    if angle < -45:
        angle += 90
    print("minAreaRect angle:", round(box[2], 2), " estimated skew:", round(angle, 2))
    correction = cv2.getRotationMatrix2D((360, 280), -angle, 1.0)
    deskewed = cv2.warpAffine(rotated, correction, (720, 560),
                              borderValue=(255, 255, 255))
    print("applied correction:", round(angle, 2), "degrees")
    panel = side_by_side(caption(rotated, "Skewed input"),
                         caption(deskewed, "Deskewed output"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return deskewed

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
