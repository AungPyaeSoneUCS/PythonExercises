"""Advanced 19 - Clone a patch seamlessly

cv2.seamlessClone mixes a source patch into a destination using Poisson
blending, so the patch matches the surrounding colour and light.

Run:
    python 19_seamless_clone.py
    python 19_seamless_clone.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 19 - Clone a patch seamlessly"


def main(path=None, show=True):
    image = load_image(path)
    source = image[310:475, 55:215].copy()
    mask = np.zeros(source.shape[:2], np.uint8)
    cv2.circle(mask, (80, 82), 70, 255, -1, cv2.LINE_AA)
    mask = cv2.GaussianBlur(mask, (21, 21), 0)
    centre = (520, 210)
    normal = cv2.seamlessClone(source, image, mask, centre, cv2.NORMAL_CLONE)
    mixed = cv2.seamlessClone(source, image, mask, centre, cv2.MIXED_CLONE)
    navy = np.full_like(image, 60)
    normal_on_navy = cv2.seamlessClone(source, navy, mask, centre, cv2.NORMAL_CLONE)
    print("clone centre:", centre, " patch size:", source.shape[1], "x", source.shape[0])
    panel = side_by_side(caption(image, "Destination"), caption(source, "Source patch"),
                         caption(normal, "NORMAL_CLONE"), caption(mixed, "MIXED_CLONE"),
                         caption(normal_on_navy, "Clone onto flat colour"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return normal

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
