"""Advanced 27 - Visualise dense optical flow

Farneback flow is computed for every pixel.  The colour image shows
direction and the arrows sample the motion field on a grid.

Run:
    python 27_farneback_arrows.py
    python 27_farneback_arrows.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 27 - Visualise dense optical flow"


def main(path=None, show=True):
    image = load_image(path)
    height, width = image.shape[:2]
    shift = np.float32([[1, 0, 8], [0, 1, 5]])
    second = cv2.warpAffine(image, shift, (width, height))
    first_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    second_gray = cv2.cvtColor(second, cv2.COLOR_BGR2GRAY)
    flow = cv2.calcOpticalFlowFarneback(first_gray, second_gray, None,
                                        0.5, 3, 21, 3, 5, 1.2, 0)
    magnitude, angle = cv2.cartToPolar(flow[..., 0], flow[..., 1])
    hsv = np.zeros((height, width, 3), np.uint8)
    hsv[..., 0] = angle * 180 / np.pi / 2
    hsv[..., 1] = 255
    hsv[..., 2] = cv2.normalize(magnitude, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    flow_view = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    arrows = second.copy()
    for y in range(30, height - 20, 40):
        for x in range(30, width - 20, 40):
            dx, dy = flow[y, x]
            if math.hypot(dx, dy) < 0.3:
                continue
            cv2.arrowedLine(arrows, (x, y), (int(x + dx * 3), int(y + dy * 3)),
                            (0, 255, 0), 1, cv2.LINE_AA, tipLength=0.35)
    print("mean flow magnitude:", round(float(magnitude.mean()), 2), "pixels")
    print("median dx, dy:", np.median(flow[..., 0]), np.median(flow[..., 1]))
    panel = side_by_side(caption(second, "Next frame"),
                         caption(flow_view, "Flow colour"),
                         caption(arrows, "Sampled motion vectors"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return flow_view

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
