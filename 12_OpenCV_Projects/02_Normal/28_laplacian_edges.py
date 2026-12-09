"""Normal 28 - Laplacian edges

The Laplacian is the second derivative of brightness.  It reacts to
rapid changes in every direction, so it highlights fine detail.

Run:
    python 28_laplacian_edges.py
    python 28_laplacian_edges.py C:/photos/your_photo.jpg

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

TITLE = "Normal 28 - Laplacian edges"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    laplacian = cv2.Laplacian(gray, cv2.CV_32F, ksize=3)
    edges = cv2.convertScaleAbs(laplacian)
    print("Laplacian min/max:", round(float(laplacian.min()), 1), round(float(laplacian.max()), 1))
    panel = side_by_side(caption(gray, "Grayscale"),
                         caption(edges, "Laplacian magnitude"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return edges

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
