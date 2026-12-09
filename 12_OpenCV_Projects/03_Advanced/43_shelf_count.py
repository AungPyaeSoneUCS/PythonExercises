"""Advanced 43 - Count products on a shelf

Products are more colourful than the shelf, so an HSV saturation mask
isolates them and contours count the stocked items.

Run:
    python 43_shelf_count.py
    python 43_shelf_count.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 43 - Count products on a shelf"


def main(path=None, show=True):
    shelf = np.full((540, 720, 3), (195, 200, 205), np.uint8)
    for row in range(3):
        y = 70 + row * 155
        cv2.rectangle(shelf, (20, y + 115), (700, y + 132), (120, 125, 130), -1)
        cv2.line(shelf, (20, y + 132), (700, y + 132), (80, 85, 90), 3)
        cv2.line(shelf, (20, y + 115), (700, y + 115), (230, 230, 230), 2)
    colours = [(50, 60, 210), (60, 190, 60), (220, 120, 40), (180, 60, 180),
               (40, 200, 220), (210, 190, 60), (90, 90, 220), (60, 160, 210)]
    occupied = [(0, 0), (0, 1), (0, 3), (0, 4), (1, 1), (1, 2), (1, 4), (1, 5),
                (2, 0), (2, 2), (2, 3), (2, 5)]
    for index, (row, column) in enumerate(occupied):
        x = 40 + column * 108
        y = 80 + row * 155
        width = 72 + (index % 3) * 8
        height = 88 + (index % 2) * 14
        colour = colours[index % len(colours)]
        cv2.rectangle(shelf, (x, y), (x + width, y + height), colour, -1, cv2.LINE_AA)
        cv2.rectangle(shelf, (x + 10, y + 12), (x + width - 10, y + 38),
                      (245, 245, 245), -1)
        cv2.putText(shelf, str(index + 1), (x + 22, y + 74), cv2.FONT_HERSHEY_SIMPLEX,
                    0.55, (245, 245, 245), 2, cv2.LINE_AA)
    hsv = cv2.cvtColor(shelf, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, (0, 70, 45), (180, 255, 255))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN,
                            cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    mock = np.zeros_like(mask)
    mock[:, :] = mask
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE,
                            cv2.getStructuringElement(cv2.MORPH_RECT, (9, 9)))
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    preview = shelf.copy()
    count = 0
    for contour in contours:
        area = cv2.contourArea(contour)
        if area < 1400:
            continue
        count += 1
        x, y, w, h = cv2.boundingRect(contour)
        cv2.rectangle(preview, (x, y), (x + w, y + h), (0, 255, 0), 2)
    print("products planted:", len(occupied), " products detected:", count)
    cv2.putText(preview, f"detected {count} products", (24, 525),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 120, 0), 2, cv2.LINE_AA)
    panel = side_by_side(caption(shelf, "Shelf"), caption(mask, "Saturation mask"),
                         caption(preview, "Counted products"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
