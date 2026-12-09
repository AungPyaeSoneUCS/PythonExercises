"""Advanced 36 - Build a motion heatmap

Foreground masks are accumulated over time.  Frequently moving areas
become hot colours, which is useful for camera placement and retail analytics.

Run:
    python 36_motion_heatmap.py
    python 36_motion_heatmap.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 36 - Build a motion heatmap"


def main(path=None, show=True):
    base = cv2.resize(sample_image(), (640, 480))
    subtractor = cv2.createBackgroundSubtractorMOG2(history=100, varThreshold=30,
                                                    detectShadows=False)
    heat = np.zeros(base.shape[:2], np.float32)
    last_frame = base
    for index in range(60):
        frame = base.copy()
        x = 40 + (index * 9) % 540
        y = int(330 + 55 * math.sin(index * 0.35))
        cv2.circle(frame, (x, y), 24, (40, 40, 220), -1, cv2.LINE_AA)
        x2 = 560 - (index * 7) % 500
        cv2.rectangle(frame, (x2, 90), (x2 + 70, 150), (60, 180, 60), -1, cv2.LINE_AA)
        mask = subtractor.apply(frame)
        heat += (mask > 200).astype(np.float32)
        last_frame = frame
    heat = cv2.GaussianBlur(heat, (15, 15), 0)
    normalized = cv2.normalize(heat, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    colour = cv2.applyColorMap(normalized, cv2.COLORMAP_JET)
    overlay = cv2.addWeighted(last_frame, 0.55, colour, 0.45, 0)
    print("hottest pixel value:", round(float(heat.max()), 1),
          "pixels with activity:", int(np.count_nonzero(heat > heat.max() * 0.5)))
    panel = side_by_side(caption(last_frame, "Final frame"),
                         caption(colour, "Motion heatmap"),
                         caption(overlay, "Heatmap overlay"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return overlay

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
