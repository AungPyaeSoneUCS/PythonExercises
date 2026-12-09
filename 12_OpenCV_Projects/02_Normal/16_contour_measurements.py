"""Normal 16 - Measure contours

contourArea and arcLength give the size and outline length of each
shape.  Both numbers are useful for filtering and classifying objects.

Run:
    python 16_contour_measurements.py
    python 16_contour_measurements.py C:/photos/your_photo.jpg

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

TITLE = "Normal 16 - Measure contours"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    cv2.rectangle(mask, (70, 150), (240, 310), 255, -1)
    cv2.circle(mask, (400, 220), 90, 255, -1)
    cv2.fillPoly(mask, [np.array([[450, 330], [540, 180], [630, 330]], np.int32)], 255)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    view = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    for contour in contours:
        area = cv2.contourArea(contour)
        perimeter = cv2.arcLength(contour, True)
        moment = cv2.moments(contour)
        cx = int(moment["m10"] / moment["m00"])
        cy = int(moment["m01"] / moment["m00"])
        print(f"area={area:8.1f}  perimeter={perimeter:8.1f}")
        cv2.drawContours(view, [contour], -1, (0, 0, 255), 2)
        cv2.putText(view, f"A={area:.0f}", (cx - 45, cy), cv2.FONT_HERSHEY_SIMPLEX,
                    0.55, (0, 255, 0), 2, cv2.LINE_AA)
        cv2.putText(view, f"P={perimeter:.0f}", (cx - 45, cy + 24),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 255), 2, cv2.LINE_AA)
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
