"""Normal 38 - Template matching

cv2.matchTemplate slides a small template over a larger image and
scores every position.  The best score marks the object.

Run:
    python 38_template_match.py
    python 38_template_match.py C:/photos/your_photo.jpg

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

TITLE = "Normal 38 - Template matching"


def main(path=None, show=True):
    image = load_image(path)
    template = image[38:158, 516:636].copy()
    response = cv2.matchTemplate(image, template, cv2.TM_CCOEFF_NORMED)
    minimum, maximum, min_location, max_location = cv2.minMaxLoc(response)
    height, width = template.shape[:2]
    x, y = max_location
    view = image.copy()
    cv2.rectangle(view, (x, y), (x + width, y + height), (0, 255, 0), 3)
    cv2.putText(view, f"score {maximum:.2f}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (0, 255, 0), 2, cv2.LINE_AA)
    print(f"best score={maximum:.3f} at ({x},{y})")
    panel = side_by_side(caption(template, "Template"), caption(view, "Best match"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
