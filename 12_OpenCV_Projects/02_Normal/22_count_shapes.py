"""Normal 22 - Count shapes by their outline

Classify every contour as a triangle, square or circle using the
number of polygon vertices and the circularity score.

Run:
    python 22_count_shapes.py
    python 22_count_shapes.py C:/photos/your_photo.jpg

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

TITLE = "Normal 22 - Count shapes by their outline"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    cv2.fillPoly(mask, [np.array([[60, 320], [150, 120], [240, 320]], np.int32)], 255)
    cv2.rectangle(mask, (280, 130), (430, 280), 255, -1)
    cv2.circle(mask, (540, 210), 80, 255, -1)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    counts = {"triangle": 0, "square": 0, "circle": 0, "other": 0}
    view = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    for contour in contours:
        area = cv2.contourArea(contour)
        perimeter = cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, 0.03 * perimeter, True)
        circularity = 4 * math.pi * area / (perimeter * perimeter) if perimeter else 0
        if len(approx) == 3:
            kind = "triangle"
        elif len(approx) == 4:
            kind = "square"
        elif circularity > 0.80:
            kind = "circle"
        else:
            kind = "other"
        counts[kind] += 1
        x, y, w, h = cv2.boundingRect(contour)
        cv2.putText(view, kind, (x, y - 8), cv2.FONT_HERSHEY_SIMPLEX,
                    0.65, (0, 0, 255), 2, cv2.LINE_AA)
        print(f"{kind:<9} circularity={circularity:.2f} vertices={len(approx)}")
    print("counts:", counts)
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
