"""Advanced 22 - Multi-scale template matching

A template is resized across many scales and matched at each one.  The
best score reports both the location and the size of the object.

Run:
    python 22_multiscale_template.py
    python 22_multiscale_template.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 22 - Multi-scale template matching"


def main(path=None, show=True):
    image = load_image(path)
    template = image[28:144, 548:664].copy()
    best = (-1.0, 1.0, 0, 0, template.shape[1], template.shape[0])
    for scale in np.arange(0.50, 1.61, 0.10):
        size = (max(12, int(template.shape[1] * scale)),
                max(12, int(template.shape[0] * scale)))
        if size[0] >= image.shape[1] or size[1] >= image.shape[0]:
            continue
        resized = cv2.resize(template, size, interpolation=cv2.INTER_AREA)
        response = cv2.matchTemplate(image, resized, cv2.TM_CCOEFF_NORMED)
        _, maximum, _, location = cv2.minMaxLoc(response)
        if maximum > best[0]:
            best = (maximum, scale, location[0], location[1], size[0], size[1])
        print(f"scale {scale:.2f}: score={maximum:.3f}")
    score, scale, x, y, width, height = best
    preview = image.copy()
    cv2.rectangle(preview, (x, y), (x + width, y + height), (0, 255, 0), 3)
    cv2.putText(preview, f"{score:.2f} at scale {scale:.1f}", (x, max(24, y - 10)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2, cv2.LINE_AA)
    print("best:", round(score, 3), "at scale", round(scale, 2),
          "location", (x, y), "size", (width, height))
    panel = side_by_side(caption(template, "Template"),
                         caption(preview, "Best multi-scale match"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
