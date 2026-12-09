"""Normal 10 - Closing fills holes

Closing is dilation followed by erosion.  It fills small black holes
and gaps without making the objects permanently larger.

Run:
    python 10_morph_close.py
    python 10_morph_close.py C:/photos/your_photo.jpg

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

TITLE = "Normal 10 - Closing fills holes"


def main(path=None, show=True):
    mask = np.zeros((400, 640), np.uint8)
    cv2.rectangle(mask, (90, 140), (330, 300), 255, -1)
    cv2.circle(mask, (460, 220), 95, 255, -1)
    rng = np.random.default_rng(9)
    for _ in range(60):
        x, y = int(rng.integers(100, 540)), int(rng.integers(120, 300))
        cv2.circle(mask, (x, y), int(rng.integers(3, 10)), 0, -1)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))
    closed = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    panel = side_by_side(caption(mask, "Objects with holes"),
                         caption(closed, "After closing"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return closed

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
