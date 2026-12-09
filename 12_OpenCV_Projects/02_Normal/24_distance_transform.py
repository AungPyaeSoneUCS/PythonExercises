"""Normal 24 - Distance transform

cv2.distanceTransform records how far each white pixel is from the
nearest black pixel.  Bright peaks are the centres of thick objects.

Run:
    python 24_distance_transform.py
    python 24_distance_transform.py C:/photos/your_photo.jpg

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

TITLE = "Normal 24 - Distance transform"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    cv2.circle(mask, (220, 200), 100, 255, -1)
    cv2.circle(mask, (430, 230), 75, 255, -1)
    distance = cv2.distanceTransform(mask, cv2.DIST_L2, 5)
    normalized = cv2.normalize(distance, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    heat = cv2.applyColorMap(normalized, cv2.COLORMAP_JET)
    peaks = (distance == cv2.dilate(distance, None)) & (distance > 0.55 * distance.max())
    ys, xs = np.where(peaks)
    for x, y in zip(xs, ys):
        cv2.drawMarker(heat, (int(x), int(y)), (255, 255, 255), cv2.MARKER_CROSS, 18, 2)
    print("distance peak value:", round(float(distance.max()), 2), " peaks:", len(xs))
    panel = side_by_side(caption(mask, "Mask"), caption(heat, "Distance heatmap"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return heat

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
