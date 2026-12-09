"""Normal 01 - Plot a grey histogram

cv2.calcHist counts how many pixels have each brightness.  The 256
bins are drawn as a bar chart next to the image.

Run:
    python 01_histogram.py
    python 01_histogram.py C:/photos/your_photo.jpg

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

TITLE = "Normal 01 - Plot a grey histogram"


def main(path=None, show=True):
    image = load_image(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    hist = cv2.calcHist([gray], [0], None, [256], [0, 256]).ravel()
    hist = cv2.normalize(hist, None, 0, 300, cv2.NORM_MINMAX)
    canvas = np.full((330, 512, 3), 255, np.uint8)
    for x in range(256):
        top = int(310 - hist[x])
        cv2.rectangle(canvas, (x * 2, top), (x * 2 + 1, 310), (70, 70, 70), -1)
    cv2.line(canvas, (0, 310), (511, 310), (0, 0, 0), 2)
    cv2.putText(canvas, "dark", (8, 326), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
    cv2.putText(canvas, "bright", (440, 326), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
    print("brightest bin:", int(np.argmax(hist)))
    panel = side_by_side(caption(gray, "Grayscale"), caption(canvas, "Histogram 0-255"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return canvas

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
