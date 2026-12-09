"""Advanced 35 - KNN background subtraction

The KNN subtractor keeps a small sample of recent background values per
pixel.  It often reacts faster than MOG2 after a scene change.

Run:
    python 35_knn_motion.py
    python 35_knn_motion.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 35 - KNN background subtraction"


def main(path=None, show=True):
    base = cv2.resize(sample_image(), (640, 480))
    subtractor = cv2.createBackgroundSubtractorKNN(history=120, dist2Threshold=500,
                                                   detectShadows=True)
    last_frame, last_mask = None, None
    for index in range(45):
        frame = base.copy()
        x = 580 - index * 11
        y = int(260 + 75 * math.cos(index * 0.22))
        cv2.circle(frame, (x, y), 30, (50, 190, 230), -1, cv2.LINE_AA)
        cv2.rectangle(frame, (120, 80 + index), (210, 150 + index),
                      (190, 80, 40), -1, cv2.LINE_AA)
        mask = subtractor.apply(frame)
        last_frame, last_mask = frame, mask
    foreground = (last_mask > 200).astype(np.uint8) * 255
    foreground = cv2.morphologyEx(foreground, cv2.MORPH_CLOSE,
                                  cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    contours, _ = cv2.findContours(foreground, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    preview = last_frame.copy()
    moving = 0
    for contour in contours:
        if cv2.contourArea(contour) < 300:
            continue
        moving += 1
        x, y, w, h = cv2.boundingRect(contour)
        cv2.rectangle(preview, (x, y), (x + w, y + h), (0, 255, 0), 2)
    print("moving objects in final frame:", moving)
    panel = side_by_side(caption(last_frame, "Final frame"),
                         caption(last_mask, "KNN mask"),
                         caption(preview, "Detected objects"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
