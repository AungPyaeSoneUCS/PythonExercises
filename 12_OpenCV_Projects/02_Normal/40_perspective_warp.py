"""Normal 40 - Perspective warp

getPerspectiveTransform maps four points to four new points.  The
inverse matrix restores the original view without the distortion.

Run:
    python 40_perspective_warp.py
    python 40_perspective_warp.py C:/photos/your_photo.jpg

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

TITLE = "Normal 40 - Perspective warp"


def main(path=None, show=True):
    image = load_image(path)
    height, width = image.shape[:2]
    source = np.float32([[0, 0], [width - 1, 0], [0, height - 1], [width - 1, height - 1]])
    destination = np.float32([[80, 60], [width - 130, 100],
                              [25, height - 70], [width - 45, height - 25]])
    forward = cv2.getPerspectiveTransform(source, destination)
    inverse = cv2.getPerspectiveTransform(destination, source)
    warped = cv2.warpPerspective(image, forward, (width, height),
                                 borderValue=(255, 255, 255))
    restored = cv2.warpPerspective(warped, inverse, (width, height),
                                   borderValue=(255, 255, 255))
    panel = side_by_side(caption(image, "Original"),
                         caption(warped, "Perspective warped"),
                         caption(restored, "Restored"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return warped

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
