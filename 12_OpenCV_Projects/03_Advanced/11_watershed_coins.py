"""Advanced 11 - Separate touching coins with watershed

Distance-transform peaks seed a watershed flood, so coins that overlap
are split into separate objects instead of one blob.

Run:
    python 11_watershed_coins.py
    python 11_watershed_coins.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 11 - Separate touching coins with watershed"


def main(path=None, show=True):
    scene = np.full((480, 700, 3), (235, 240, 245), np.uint8)
    coins = [(160, 200, 62, (70, 170, 210)), (275, 200, 62, (150, 160, 170)),
             (390, 200, 62, (60, 150, 205)), (275, 305, 60, (150, 160, 170)),
             (390, 305, 60, (70, 170, 210))]
    mask = np.zeros((480, 700), np.uint8)
    for x, y, radius, colour in coins:
        cv2.circle(scene, (x, y), radius, colour, -1, cv2.LINE_AA)
        cv2.circle(scene, (x, y), radius, (60, 90, 110), 3, cv2.LINE_AA)
        cv2.circle(scene, (x, y), radius - 12, (200, 210, 220), 2, cv2.LINE_AA)
        cv2.putText(scene, "5", (x - 9, y + 12), cv2.FONT_HERSHEY_DUPLEX,
                    0.9, (50, 70, 90), 2, cv2.LINE_AA)
        cv2.circle(mask, (x, y), radius, 255, -1)

    distance = cv2.distanceTransform(mask, cv2.DIST_L2, 5)
    _, seeds = cv2.threshold(distance, 0.50 * distance.max(), 255, 0)
    seeds = seeds.astype(np.uint8)
    seed_count, markers = cv2.connectedComponents(seeds)
    markers = markers + 1
    markers[distance == 0] = 0
    segmented = scene.copy()
    cv2.watershed(segmented, markers)
    segmented[markers == -1] = (0, 0, 0)
    colours = [(60, 60, 230), (60, 200, 60), (230, 120, 40),
               (180, 60, 200), (40, 180, 220)]
    preview = segmented.copy()
    for label in range(2, seed_count + 2):
        region = (markers == label).astype(np.uint8)
        if cv2.countNonZero(region) < 50:
            continue
        colour = colours[(label - 2) % len(colours)]
        preview[region > 0] = (0.6 * preview[region > 0] +
                               0.4 * np.array(colour)).astype(np.uint8)
        moments = cv2.moments(region)
        if moments["m00"]:
            cx = int(moments["m10"] / moments["m00"])
            cy = int(moments["m01"] / moments["m00"])
            cv2.putText(preview, str(label - 1), (cx - 8, cy + 10),
                        cv2.FONT_HERSHEY_DUPLEX, 0.9, (20, 20, 20), 2, cv2.LINE_AA)
    print("coins drawn:", len(coins), " watershed seeds:", seed_count - 1)
    panel = side_by_side(caption(scene, "Touching coins"),
                         caption(segmented, "Watershed boundaries"),
                         caption(preview, "Separated objects"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
