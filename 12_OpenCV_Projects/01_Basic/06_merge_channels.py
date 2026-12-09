"""Basic 06 - Merge channels back together

Split the image, merge the planes again and prove the result is
identical.  Then merge them in a different order to swap colours.

Run:
    python 06_merge_channels.py
    python 06_merge_channels.py C:/photos/your_photo.jpg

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

TITLE = "Basic 06 - Merge channels back together"


def main(path=None, show=True):
    image = load_image(path)
    blue, green, red = cv2.split(image)
    rebuilt = cv2.merge([blue, green, red])
    swapped = cv2.merge([red, green, blue])
    print("Rebuilt image identical to original:", np.array_equal(image, rebuilt))
    panel = side_by_side(caption(image, "Original"), caption(swapped, "Merged as R, G, B"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return rebuilt

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
