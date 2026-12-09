"""Normal 43 - Inpaint scratched damage

cv2.inpaint rebuilds damaged pixels from their surroundings.  The
mask marks only the scratches, not the whole picture.

Run:
    python 43_inpaint_damage.py
    python 43_inpaint_damage.py C:/photos/your_photo.jpg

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

TITLE = "Normal 43 - Inpaint scratched damage"


def main(path=None, show=True):
    image = sample_image()
    damaged = image.copy()
    mask = np.zeros(image.shape[:2], np.uint8)
    rng = np.random.default_rng(17)
    for _ in range(9):
        x1, y1 = int(rng.integers(40, 680)), int(rng.integers(40, 500))
        x2 = x1 + int(rng.integers(-90, 90))
        y2 = y1 + int(rng.integers(-70, 70))
        colour = tuple(int(v) for v in rng.integers(180, 255, 3))
        cv2.line(damaged, (x1, y1), (x2, y2), colour, 3, cv2.LINE_AA)
        cv2.line(mask, (x1, y1), (x2, y2), 255, 9, cv2.LINE_AA)
    restored = cv2.inpaint(damaged, mask, inpaintRadius=5, flags=cv2.INPAINT_TELEA)
    panel = side_by_side(caption(damaged, "Scratched"),
                         caption(mask, "Damage mask"),
                         caption(restored, "Inpainted"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return restored

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
