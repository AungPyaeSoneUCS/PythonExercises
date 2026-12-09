"""Normal 23 - Connected components

cv2.connectedComponentsWithStats labels every separate white region and
returns its area, bounding box and centre in one call.

Run:
    python 23_connected_components.py
    python 23_connected_components.py C:/photos/your_photo.jpg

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

TITLE = "Normal 23 - Connected components"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    rng = np.random.default_rng(11)
    for _ in range(14):
        x, y = int(rng.integers(50, 590)), int(rng.integers(50, 350))
        if rng.random() < 0.5:
            cv2.circle(mask, (x, y), int(rng.integers(14, 34)), 255, -1)
        else:
            w, h = int(rng.integers(25, 60)), int(rng.integers(25, 60))
            cv2.rectangle(mask, (x, y), (x + w, y + h), 255, -1)
    count, labels, stats, centroids = cv2.connectedComponentsWithStats(mask, 8)
    colors = rng.integers(50, 255, (count, 3), dtype=np.uint8)
    colors[0] = (25, 25, 25)
    view = colors[labels]
    print("components including background:", count)
    for index in range(1, count):
        area = stats[index, cv2.CC_STAT_AREA]
        cx, cy = centroids[index]
        cv2.putText(view, str(area), (int(cx) - 18, int(cy)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 0), 2, cv2.LINE_AA)
        print(f"component {index}: area={area} bbox={tuple(stats[index, :4])}")
    if show:
        cv2.imshow(TITLE, view)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
