"""Advanced 39 - Remove shadows from a document

Dividing the image by a heavily blurred version of itself estimates the
illumination and flattens uneven shadows before thresholding.

Run:
    python 39_document_cleanup.py
    python 39_document_cleanup.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 39 - Remove shadows from a document"


def main(path=None, show=True):
    document = np.full((560, 720, 3), 250, np.uint8)
    for line in range(9):
        y = 70 + line * 52
        cv2.putText(document, f"Invoice line {line + 1}: item description and price",
                    (50, y), cv2.FONT_HERSHEY_SIMPLEX, 0.62, (35, 35, 35), 1, cv2.LINE_AA)
    cv2.putText(document, "SHADOW TEST DOCUMENT", (180, 530), cv2.FONT_HERSHEY_DUPLEX,
                0.85, (20, 20, 20), 2, cv2.LINE_AA)
    height, width = document.shape[:2]
    xx, yy = np.meshgrid(np.linspace(0, 1, width), np.linspace(0, 1, height))
    shadow = 0.42 + 0.58 * (0.35 + 0.65 * xx) * (0.55 + 0.45 * yy)
    shaded = np.clip(document.astype(np.float32) * shadow[..., None], 0, 255).astype(np.uint8)
    rng = np.random.default_rng(111)
    shaded = np.clip(shaded.astype(np.int16) +
                     rng.normal(0, 5, shaded.shape).astype(np.int16), 0, 255).astype(np.uint8)

    gray = cv2.cvtColor(shaded, cv2.COLOR_BGR2GRAY)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (51, 51))
    background = cv2.morphologyEx(gray, cv2.MORPH_CLOSE, kernel)
    background = cv2.GaussianBlur(background, (0, 0), 9)
    flattened = cv2.divide(gray, background, scale=255)
    _, binary = cv2.threshold(flattened, 0, 255,
                              cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    print("mean before:", round(float(gray.mean()), 1),
          " after:", round(float(flattened.mean()), 1))
    panel = side_by_side(caption(shaded, "Uneven shadow"),
                         caption(background, "Estimated illumination"),
                         caption(flattened, "Flattened document"),
                         caption(binary, "Otsu threshold"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return flattened

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
