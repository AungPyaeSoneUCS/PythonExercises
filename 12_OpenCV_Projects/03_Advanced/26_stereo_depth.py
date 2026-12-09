"""Advanced 26 - Stereo disparity from a dot pattern

A random-dot stereo pair is built with three known depth planes.
StereoSGBM recovers a disparity map that matches those planes.

Run:
    python 26_stereo_depth.py
    python 26_stereo_depth.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 26 - Stereo disparity from a dot pattern"


def main(path=None, show=True):
    height, width = 240, 320
    rng = np.random.default_rng(61)
    left = (rng.integers(0, 2, (height, width), dtype=np.uint8) * 255)
    left = cv2.GaussianBlur(left, (3, 3), 0)
    left = cv2.normalize(left, None, 0, 255, cv2.NORM_MINMAX)
    disparity = np.full((height, width), 4, np.float32)
    disparity[60:180, 60:150] = 14
    disparity[100:165, 200:285] = 22
    yy, xx = np.mgrid[0:height, 0:width]
    map_x = (xx.astype(np.float32) + disparity)
    map_y = yy.astype(np.float32)
    right = cv2.remap(left, map_x, map_y, cv2.INTER_NEAREST,
                      borderMode=cv2.BORDER_WRAP)
    matcher = cv2.StereoSGBM_create(
        minDisparity=0, numDisparities=32, blockSize=7,
        P1=8 * 7 * 7, P2=32 * 7 * 7, uniquenessRatio=8,
        speckleWindowSize=80, speckleRange=2, disp12MaxDiff=2)
    raw = matcher.compute(left, right).astype(np.float32) / 16.0
    raw[raw < 0] = 0
    valid = raw > 0
    print("valid disparity pixels:", int(valid.sum()), "of", raw.size)
    print("disparity range:", round(float(raw[valid].min()), 2),
          "to", round(float(raw[valid].max()), 2))
    for name, mask in (("background", np.ones_like(valid)),
                       ("middle", (xx >= 60) & (xx < 150) & (yy >= 60) & (yy < 180)),
                       ("front", (xx >= 200) & (xx < 285) & (yy >= 100) & (yy < 165))):
        values = raw[mask]
        print(f"{name:<10} median disparity: {np.median(values):.2f}")
    colour = cv2.applyColorMap(cv2.normalize(raw, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8),
                               cv2.COLORMAP_TURBO)
    panel = side_by_side(caption(left, "Left dot pattern"),
                         caption(right, "Right dot pattern"),
                         caption(colour, "SGBM disparity"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return colour

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
