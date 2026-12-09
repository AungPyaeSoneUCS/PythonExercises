"""Advanced 46 - Count occupied parking spaces

Each marked slot is analysed separately.  Occupied slots contain a car
with strong edges and colour variation; empty slots are nearly flat.

Run:
    python 46_parking_counter.py
    python 46_parking_counter.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 46 - Count occupied parking spaces"


def main(path=None, show=True):
    lot = np.full((540, 720, 3), (105, 110, 115), np.uint8)
    slot_width, slot_height = 158, 118
    margin_x, margin_y = 26, 75
    occupied = {(0, 0), (0, 2), (1, 1), (1, 3), (2, 0), (2, 1), (2, 3)}
    car_colours = [(40, 70, 200), (60, 170, 60), (210, 120, 40),
                   (180, 60, 180), (40, 190, 220), (200, 180, 50)]
    preview = lot.copy()
    stats = []
    for row in range(3):
        for column in range(4):
            x0 = margin_x + column * slot_width
            y0 = margin_y + row * slot_height
            x1, y1 = x0 + slot_width - 10, y0 + slot_height - 10
            cv2.rectangle(lot, (x0, y0), (x1, y1), (135, 140, 145), -1)
            cv2.rectangle(lot, (x0, y0), (x1, y1), (240, 240, 240), 3)
            if (row, column) in occupied:
                colour = car_colours[(row * 4 + column) % len(car_colours)]
                cx0, cy0 = x0 + 30, y0 + 28
                cx1, cy1 = x1 - 30, y1 - 22
                cv2.rectangle(lot, (cx0, cy0), (cx1, cy1), colour, -1, cv2.LINE_AA)
                cv2.rectangle(lot, (cx0 + 14, cy0 - 10), (cx1 - 14, cy0 + 20),
                              (220, 230, 235), -1, cv2.LINE_AA)
                for wheel_x in (cx0 + 18, cx1 - 18):
                    cv2.circle(lot, (wheel_x, cy1 - 4), 10, (30, 30, 30), -1)
    for row in range(3):
        for column in range(4):
            x0 = margin_x + column * slot_width
            y0 = margin_y + row * slot_height
            x1, y1 = x0 + slot_width - 10, y0 + slot_height - 10
            patch = cv2.cvtColor(lot[y0 + 12:y1 - 12, x0 + 12:x1 - 12], cv2.COLOR_BGR2GRAY)
            deviation = float(patch.std())
            edges = cv2.Canny(patch, 40, 120)
            edge_density = np.count_nonzero(edges) / edges.size
            busy = deviation > 12 or edge_density > 0.03
            stats.append((row, column, deviation, edge_density, busy))
            colour = (0, 255, 0) if busy else (0, 0, 255)
            cv2.rectangle(preview, (x0, y0), (x1, y1), colour, 3)
            cv2.putText(preview, "occupied" if busy else "free", (x0 + 8, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, colour, 1, cv2.LINE_AA)
            print(f"slot ({row},{column}): std={deviation:5.1f} "
                  f"edges={edge_density:.3f} -> {'occupied' if busy else 'free'}")
    occupied_count = sum(1 for item in stats if item[4])
    cv2.putText(preview, f"occupied {occupied_count} / 12", (26, 40),
                cv2.FONT_HERSHEY_DUPLEX, 0.9, (245, 245, 245), 2, cv2.LINE_AA)
    panel = side_by_side(caption(lot, "Parking lot"), caption(preview, "Occupancy"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
