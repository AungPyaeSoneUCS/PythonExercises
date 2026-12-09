"""Basic 14 - Bitwise AND on masks

Two overlapping white discs are combined with cv2.bitwise_and.  Only
the area where both masks are white survives.

Run:
    python 14_bitwise_and.py
    python 14_bitwise_and.py C:/photos/your_photo.jpg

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

TITLE = "Basic 14 - Bitwise AND on masks"


def main(path=None, show=True):
    mask_a = np.zeros((400, 640, 3), np.uint8)
    mask_b = np.zeros_like(mask_a)
    cv2.circle(mask_a, (240, 200), 130, (255, 255, 255), -1)
    cv2.circle(mask_b, (400, 200), 130, (255, 255, 255), -1)
    result = cv2.bitwise_and(mask_a, mask_b)
    panel = side_by_side(caption(mask_a, "Mask A"),
                         caption(mask_b, "Mask B"),
                         caption(result, "A AND B"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return result

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
