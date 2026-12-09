"""Normal 42 - Ripple with remap

cv2.remap reads every output pixel from a coordinate stored in a map.
Sine waves in the maps create a glass-like ripple.

Run:
    python 42_remap_ripple.py
    python 42_remap_ripple.py C:/photos/your_photo.jpg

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

TITLE = "Normal 42 - Ripple with remap"


def main(path=None, show=True):
    image = load_image(path)
    height, width = image.shape[:2]
    grid_x, grid_y = np.meshgrid(np.arange(width), np.arange(height))
    amplitude = 12
    map_x = (grid_x + amplitude * np.sin(2 * np.pi * grid_y / 55)).astype(np.float32)
    map_y = (grid_y + amplitude * np.sin(2 * np.pi * grid_x / 80)).astype(np.float32)
    rippled = cv2.remap(image, map_x, map_y, cv2.INTER_LINEAR,
                        borderMode=cv2.BORDER_REFLECT)
    print("ripple amplitude:", amplitude, "pixels")
    panel = side_by_side(caption(image, "Original"), caption(rippled, "Rippled"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return rippled

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
