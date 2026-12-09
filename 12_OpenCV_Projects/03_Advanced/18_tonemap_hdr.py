"""Advanced 18 - Tonemap a high dynamic range image

A synthetic radiance map has values far beyond 0-255.  Drago tone
mapping compresses the range so it can be displayed.

Run:
    python 18_tonemap_hdr.py
    python 18_tonemap_hdr.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 18 - Tonemap a high dynamic range image"


def main(path=None, show=True):
    image = sample_image()
    radiance = (image.astype(np.float32) / 255.0) ** 2.2 * 10.0
    radiance[90:170, 560:650] *= 6.0
    print("radiance range:", round(float(radiance.min()), 3), "to",
          round(float(radiance.max()), 3))
    tonemap = cv2.createTonemapDrago(2.2, 1.1, 0.85)
    mapped = tonemap.process(radiance)
    mapped = np.nan_to_num(mapped, nan=0.0, posinf=1.0, neginf=0.0)
    mapped = np.clip(mapped * 255, 0, 255).astype(np.uint8)
    clipped = np.clip(radiance / radiance.max() * 255, 0, 255).astype(np.uint8)
    panel = side_by_side(caption(image, "Display-referred input"),
                         caption(clipped, "Linear clip"),
                         caption(mapped, "Drago tonemap"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return mapped

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
