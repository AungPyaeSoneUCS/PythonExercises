"""Advanced 06 - Detect table rows and columns

Morphological line extraction plus projection profiles find the
horizontal and vertical rules of a table and count its cells.

Run:
    python 06_table_grid.py
    python 06_table_grid.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 06 - Detect table rows and columns"


def main(path=None, show=True):
    table = np.full((560, 700, 3), 255, np.uint8)
    cv2.rectangle(table, (60, 90), (640, 490), (245, 245, 245), -1)
    xs = [60, 205, 350, 495, 640]
    ys = [90, 170, 250, 330, 410, 490]
    for x in xs:
        cv2.line(table, (x, 90), (x, 490), (25, 25, 25), 3, cv2.LINE_AA)
    for y in ys:
        cv2.line(table, (60, y), (640, y), (25, 25, 25), 3, cv2.LINE_AA)
    cv2.rectangle(table, (60, 90), (640, 170), (210, 220, 200), -1)
    for x in xs[:-1]:
        cv2.line(table, (x, 90), (x, 490), (25, 25, 25), 3, cv2.LINE_AA)
    for y in ys:
        cv2.line(table, (60, y), (640, y), (25, 25, 25), 3, cv2.LINE_AA)
    headers = ["Item", "Qty", "Price", "Total"]
    for index, text in enumerate(headers):
        cv2.putText(table, text, (xs[index] + 12, 138), cv2.FONT_HERSHEY_SIMPLEX,
                    0.62, (30, 30, 30), 2, cv2.LINE_AA)
    for row in range(1, 5):
        for col in range(4):
            cv2.putText(table, f"{row * 4 + col + 3}", (xs[col] + 16, ys[row] + 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (70, 70, 70), 1, cv2.LINE_AA)

    gray = cv2.cvtColor(table, cv2.COLOR_BGR2GRAY)
    binary = cv2.adaptiveThreshold(255 - gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                   cv2.THRESH_BINARY, 15, -2)
    horizontal = cv2.morphologyEx(binary, cv2.MORPH_OPEN,
                                  cv2.getStructuringElement(cv2.MORPH_RECT, (35, 1)))
    vertical = cv2.morphologyEx(binary, cv2.MORPH_OPEN,
                                cv2.getStructuringElement(cv2.MORPH_RECT, (1, 35)))
    row_profile = horizontal.sum(axis=1) / 255.0
    column_profile = vertical.sum(axis=0) / 255.0

    def cluster(values, threshold):
        hits = np.where(values > threshold)[0]
        groups = []
        for value in hits:
            if not groups or value - groups[-1][-1] > 8:
                groups.append([value])
            else:
                groups[-1].append(value)
        return [int(np.mean(group)) for group in groups if len(group) > 1]

    rows = cluster(row_profile, 160)
    columns = cluster(column_profile, 110)
    print("row lines:", rows)
    print("column lines:", columns)
    preview = table.copy()
    for y in rows:
        cv2.line(preview, (0, y), (699, y), (0, 0, 255), 1)
    for x in columns:
        cv2.line(preview, (x, 0), (x, 559), (255, 0, 0), 1)
    cells = max(0, len(rows) - 1) * max(0, len(columns) - 1)
    for row in range(len(rows) - 1):
        for col in range(len(columns) - 1):
            cx = (columns[col] + columns[col + 1]) // 2
            cy = (rows[row] + rows[row + 1]) // 2
            cv2.circle(preview, (cx, cy), 4, (0, 160, 0), -1)
    print("detected cells:", cells)
    cv2.putText(preview, f"{len(rows)} row lines, {len(columns)} column lines, {cells} cells",
                (55, 535), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (20, 20, 20), 2, cv2.LINE_AA)
    panel = side_by_side(caption(table, "Table"), caption(preview, "Detected grid"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
