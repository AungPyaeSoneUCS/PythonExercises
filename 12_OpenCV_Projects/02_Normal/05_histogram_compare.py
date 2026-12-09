"""Normal 05 - Compare histograms

cv2.compareHist scores how similar two histograms are.  Correlation
near 1 means similar; chi-square and Bhattacharyya near 0 also mean similar.

Run:
    python 05_histogram_compare.py
    python 05_histogram_compare.py C:/photos/your_photo.jpg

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

TITLE = "Normal 05 - Compare histograms"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    variants = [
        ("original", gray),
        ("brighter", cv2.convertScaleAbs(gray, alpha=1.15, beta=45)),
        ("negative", cv2.bitwise_not(gray)),
    ]
    histograms = [cv2.calcHist([item], [0], None, [64], [0, 256]).ravel()
                  for _, item in variants]
    methods = [
        ("correlation", cv2.HISTCMP_CORREL),
        ("chi-square", cv2.HISTCMP_CHISQR),
        ("intersection", cv2.HISTCMP_INTERSECT),
        ("bhattacharyya", cv2.HISTCMP_BHATTACHARYYA),
    ]
    for name, method in methods:
        scores = [cv2.compareHist(histograms[0], h, method) for h in histograms[1:]]
        print(f"{name:<14} brighter={scores[0]:8.3f}  negative={scores[1]:8.3f}")
    panel = side_by_side(caption(variants[0][1], "Original"),
                         caption(variants[1][1], "Brighter"),
                         caption(variants[2][1], "Negative"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return panel

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
