"""Normal 18 - Rotated rectangles

cv2.minAreaRect finds the tightest rotated rectangle around a shape.
boxPoints converts it to four corner points that can be drawn.

Run:
    python 18_contour_rotated_rect.py
    python 18_contour_rotated_rect.py C:/photos/your_photo.jpg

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

TITLE = "Normal 18 - Rotated rectangles"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    rotated = np.array([[150, 150], [430, 100], [480, 280], [200, 330]], np.int32)
    cv2.fillPoly(mask, [rotated], 255)
    cv2.circle(mask, (540, 320), 55, 255, -1)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    view = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    for contour in contours:
        rect = cv2.minAreaRect(contour)
        corners = cv2.boxPoints(rect).astype(np.int32)
        cv2.drawContours(view, [corners], 0, (0, 255, 0), 2)
        (cx, cy), (w, h), angle = rect
        print(f"centre=({cx:.1f},{cy:.1f}) size=({w:.1f},{h:.1f}) angle={angle:.1f}")
        cv2.putText(view, f"{angle:.0f} deg", (int(cx) - 35, int(cy)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2, cv2.LINE_AA)
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
