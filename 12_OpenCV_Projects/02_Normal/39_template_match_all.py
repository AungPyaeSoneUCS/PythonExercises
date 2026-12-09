"""Normal 39 - Find every template match

Repeated objects produce several peaks in the correlation map.  After
each match the peak is erased and the search continues.

Run:
    python 39_template_match_all.py
    python 39_template_match_all.py C:/photos/your_photo.jpg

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

TITLE = "Normal 39 - Find every template match"


def main(path=None, show=True):
    scene = np.full((420, 700, 3), 250, np.uint8)
    star_mask = np.zeros((70, 70), np.uint8)
    points = []
    for i in range(10):
        radius = 32 if i % 2 == 0 else 13
        angle = -np.pi / 2 + i * np.pi / 5
        points.append([35 + radius * np.cos(angle), 35 + radius * np.sin(angle)])
    star = np.array(points, np.int32)
    cv2.fillPoly(star_mask, [star], 255)
    template = np.full((70, 70, 3), 250, np.uint8)
    template[star_mask == 255] = (40, 40, 200)
    spots = [(30, 40), (180, 60), (330, 30), (470, 90), (560, 210), (250, 220), (80, 280)]
    for x, y in spots:
        scene[y:y + 70, x:x + 70][star_mask == 255] = (40, 40, 200)
    result = cv2.matchTemplate(scene, template, cv2.TM_CCOEFF_NORMED)
    view = scene.copy()
    found = 0
    while True:
        _, maximum, _, location = cv2.minMaxLoc(result)
        if maximum < 0.80:
            break
        x, y = location
        cv2.rectangle(view, (x, y), (x + 70, y + 70), (0, 255, 0), 2)
        result[max(0, y - 15):y + 85, max(0, x - 15):x + 85] = 0
        found += 1
    print("stars planted:", len(spots), " matches found:", found)
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
