"""Advanced 20 - Stitch a panorama

Two overlapping views of a textured scene are matched and blended by
cv2.Stitcher into a single wide panorama.

Run:
    python 20_panorama_stitch.py
    python 20_panorama_stitch.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 20 - Stitch a panorama"


def main(path=None, show=True):
    rng = np.random.default_rng(44)
    width, height = 1200, 440
    wide = np.full((height, width, 3), 238, np.uint8)
    for index in range(260):
        x, y = int(rng.integers(0, width)), int(rng.integers(0, height))
        colour = tuple(int(v) for v in rng.integers(20, 235, 3))
        kind = int(rng.integers(0, 4))
        if kind == 0:
            cv2.circle(wide, (x, y), int(rng.integers(8, 30)), colour, -1, cv2.LINE_AA)
        elif kind == 1:
            cv2.rectangle(wide, (x, y), (x + int(rng.integers(12, 55)),
                                        y + int(rng.integers(12, 55))), colour, -1)
        elif kind == 2:
            cv2.putText(wide, str(int(rng.integers(10, 99))), (x, y),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, colour, 2, cv2.LINE_AA)
        else:
            cv2.line(wide, (x, y), (x + int(rng.integers(-40, 40)),
                                    y + int(rng.integers(-40, 40))), colour, 3, cv2.LINE_AA)
    left = wide[:, :780].copy()
    right = wide[:, 420:].copy()
    stitcher = cv2.Stitcher_create()
    status, panorama = stitcher.stitch([left, right])
    print("stitcher status:", status, "(0 means success)")
    if status == cv2.Stitcher_OK and panorama is not None:
        print("panorama size:", panorama.shape[1], "x", panorama.shape[0])
    else:
        print("stitching failed, showing the two inputs side by side")
        panorama = np.hstack([left, right])
    panel = side_by_side(caption(left, "Left view"), caption(right, "Right view"),
                         caption(panorama, "Stitched panorama"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return panorama

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
