"""Basic 25 - Draw marker symbols

cv2.drawMarker draws centred symbols that are useful for keypoints
and calibration targets.

Run:
    python 25_draw_markers.py
    python 25_draw_markers.py C:/photos/your_photo.jpg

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

TITLE = "Basic 25 - Draw marker symbols"


def main(path=None, show=True):
    canvas = np.full((380, 760, 3), 30, np.uint8)
    markers = [("CROSS", cv2.MARKER_CROSS), ("TILTED", cv2.MARKER_TILTED_CROSS),
               ("STAR", cv2.MARKER_STAR), ("DIAMOND", cv2.MARKER_DIAMOND),
               ("SQUARE", cv2.MARKER_SQUARE), ("TRI UP", cv2.MARKER_TRIANGLE_UP),
               ("TRI DOWN", cv2.MARKER_TRIANGLE_DOWN)]
    for i, (name, kind) in enumerate(markers):
        x = 90 + (i % 4) * 185
        y = 100 + (i // 4) * 170
        cv2.drawMarker(canvas, (x, y), (0, 255, 255), kind, 46, 3, cv2.LINE_AA)
        cv2.putText(canvas, name, (x - 42, y + 55), cv2.FONT_HERSHEY_SIMPLEX,
                    0.55, (255, 255, 255), 1, cv2.LINE_AA)
    if show:
        cv2.imshow(TITLE, canvas)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return canvas

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
