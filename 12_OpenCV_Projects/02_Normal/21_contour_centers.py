"""Normal 21 - Find contour centres

Image moments turn a binary shape into its area and centre of mass,
which is more stable than the centre of a bounding box.

Run:
    python 21_contour_centers.py
    python 21_contour_centers.py C:/photos/your_photo.jpg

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

TITLE = "Normal 21 - Find contour centres"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    cv2.rectangle(mask, (70, 150), (240, 310), 255, -1)
    cv2.circle(mask, (400, 220), 90, 255, -1)
    cv2.fillPoly(mask, [np.array([[450, 330], [540, 180], [630, 330]], np.int32)], 255)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    view = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    for contour in contours:
        moment = cv2.moments(contour)
        area = moment["m00"]
        cx = int(moment["m10"] / area)
        cy = int(moment["m01"] / area)
        cv2.drawMarker(view, (cx, cy), (0, 0, 255), cv2.MARKER_CROSS, 30, 3)
        cv2.putText(view, f"({cx},{cy})", (cx - 40, cy + 28), cv2.FONT_HERSHEY_SIMPLEX,
                    0.55, (0, 255, 0), 2, cv2.LINE_AA)
        print(f"centre=({cx},{cy}) area={area:.0f}")
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
