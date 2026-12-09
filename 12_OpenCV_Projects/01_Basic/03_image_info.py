"""Basic 03 - Inspect image properties

Print width, height, channels, data type, memory size and pixel
statistics, then draw the same facts on top of the picture.

Run:
    python 03_image_info.py
    python 03_image_info.py C:/photos/your_photo.jpg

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

TITLE = "Basic 03 - Inspect image properties"


def main(path=None, show=True):
    image = load_image(path)
    height, width = image.shape[:2]
    channels = image.shape[2] if image.ndim == 3 else 1
    print(f"width={width}  height={height}  channels={channels}")
    print(f"dtype={image.dtype}  bytes={image.nbytes}")
    print(f"min={image.min()}  max={image.max()}  mean={image.mean():.1f}")

    panel = image.copy()
    facts = [f"{width} x {height}", f"{channels} channels", f"dtype {image.dtype}"]
    for i, text in enumerate(facts):
        cv2.putText(panel, text, (24, 44 + i * 38), cv2.FONT_HERSHEY_SIMPLEX,
                    0.95, (0, 0, 0), 6, cv2.LINE_AA)
        cv2.putText(panel, text, (24, 44 + i * 38), cv2.FONT_HERSHEY_SIMPLEX,
                    0.95, (255, 255, 255), 2, cv2.LINE_AA)
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return panel

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
