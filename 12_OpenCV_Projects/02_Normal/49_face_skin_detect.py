"""Normal 49 - Detect a face by skin colour

Skin has a narrow range in the YCrCb colour space.  The largest skin
blob gives a useful face region without a trained face model.

Run:
    python 49_face_skin_detect.py
    python 49_face_skin_detect.py C:/photos/your_photo.jpg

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

TITLE = "Normal 49 - Detect a face by skin colour"


def main(path=None, show=True):
    if path:
        image = load_image(path)
    else:
        image = np.full((480, 420, 3), (200, 170, 140), np.uint8)
        cv2.ellipse(image, (210, 250), (110, 140), 0, 0, 360, (150, 190, 235), -1)
        cv2.rectangle(image, (170, 360), (250, 470), (150, 190, 235), -1)
        cv2.ellipse(image, (210, 150), (120, 78), 0, 180, 360, (40, 45, 60), -1)
        for eye_x in (170, 250):
            cv2.ellipse(image, (eye_x, 225), (20, 12), 0, 0, 360, (255, 255, 255), -1)
            cv2.circle(image, (eye_x, 225), 7, (40, 40, 50), -1)
        cv2.ellipse(image, (210, 285), (16, 26), 0, 0, 360, (120, 160, 210), -1)
        cv2.ellipse(image, (210, 330), (38, 15), 0, 0, 180, (60, 80, 160), 4)
    y_cr_cb = cv2.cvtColor(image, cv2.COLOR_BGR2YCrCb)
    mask = cv2.inRange(y_cr_cb, (0, 133, 77), (255, 173, 127))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8))
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    view = image.copy()
    if contours:
        face = max(contours, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(face)
        cv2.rectangle(view, (x, y), (x + w, y + h), (0, 255, 0), 3)
        cv2.putText(view, "face region", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 255, 0), 2, cv2.LINE_AA)
        print(f"skin box: x={x} y={y} w={w} h={h}")
    panel = side_by_side(caption(image, "Portrait"),
                         caption(mask, "YCrCb skin mask"),
                         caption(view, "Detected region"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
