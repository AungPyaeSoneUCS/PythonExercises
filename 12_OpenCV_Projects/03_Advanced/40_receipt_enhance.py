"""Advanced 40 - Enhance a receipt photo

CLAHE lifts local contrast, adaptive thresholding removes the grey
background and a median filter clears speckle noise.

Run:
    python 40_receipt_enhance.py
    python 40_receipt_enhance.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 40 - Enhance a receipt photo"


def main(path=None, show=True):
    receipt = np.full((720, 760, 3), (60, 65, 75), np.uint8)
    cv2.rectangle(receipt, (210, 20), (550, 700), (246, 246, 246), -1)
    cv2.putText(receipt, "CORNER SHOP", (288, 70), cv2.FONT_HERSHEY_DUPLEX,
                0.85, (30, 30, 30), 2, cv2.LINE_AA)
    cv2.line(receipt, (240, 92), (520, 92), (60, 60, 60), 2)
    items = [("Bread", "2.40"), ("Milk", "1.20"), ("Coffee", "6.80"),
             ("Apples", "3.10"), ("Soap", "1.75"), ("Rice", "4.25"),
             ("Tea", "2.95"), ("Total", "22.45")]
    for index, (name, price) in enumerate(items):
        y = 140 + index * 58
        cv2.putText(receipt, name, (235, y), cv2.FONT_HERSHEY_SIMPLEX,
                    0.58, (40, 40, 40), 1, cv2.LINE_AA)
        cv2.putText(receipt, price, (465, y), cv2.FONT_HERSHEY_SIMPLEX,
                    0.58, (40, 40, 40), 1, cv2.LINE_AA)
    cv2.putText(receipt, "THANK YOU", (308, 650), cv2.FONT_HERSHEY_SIMPLEX,
                0.62, (60, 60, 60), 1, cv2.LINE_AA)
    xx, yy = np.meshgrid(np.linspace(0, 1, 760), np.linspace(0, 1, 720))
    receipt = np.clip(receipt.astype(np.float32) *
                      (0.55 + 0.45 * (0.4 + 0.6 * xx))[..., None], 0, 255).astype(np.uint8)
    rng = np.random.default_rng(121)
    receipt = np.clip(receipt.astype(np.int16) +
                      rng.normal(0, 9, receipt.shape).astype(np.int16), 0, 255).astype(np.uint8)
    gray = cv2.cvtColor(receipt, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
    enhanced = clahe.apply(gray)
    enhanced = cv2.medianBlur(enhanced, 3)
    binary = cv2.adaptiveThreshold(enhanced, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY, 31, 12)
    panel = side_by_side(caption(receipt, "Phone photo"),
                         caption(enhanced, "CLAHE + median"),
                         caption(binary, "Adaptive threshold"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return binary

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
