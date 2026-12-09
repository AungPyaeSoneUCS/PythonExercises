"""Normal 04 - CLAHE local contrast

CLAHE (contrast limited adaptive histogram equalisation) boosts local
detail without blowing out the whole image.  It is applied to LAB's L channel.

Run:
    python 04_clahe_contrast.py
    python 04_clahe_contrast.py C:/photos/your_photo.jpg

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

TITLE = "Normal 04 - CLAHE local contrast"


def main(path=None, show=True):
    image = load_image(path)
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    l_plane, a_plane, b_plane = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    l_plane = clahe.apply(l_plane)
    enhanced = cv2.cvtColor(cv2.merge([l_plane, a_plane, b_plane]), cv2.COLOR_LAB2BGR)
    panel = side_by_side(caption(image, "Original"),
                         caption(enhanced, "CLAHE clip 3.0"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return enhanced

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
