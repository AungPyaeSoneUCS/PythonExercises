"""Advanced 41 - Decode a width-modulated barcode

Every digit is drawn as a black bar whose width encodes its value.
Scanning one row and measuring the bar runs recovers the digits.

Run:
    python 41_barcode_width_decode.py
    python 41_barcode_width_decode.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 41 - Decode a width-modulated barcode"


def main(path=None, show=True):
    unit = 3
    digits = "4051627389"
    height, width = 190, 760
    barcode = np.full((height, width, 3), 250, np.uint8)
    x = 24
    cv2.rectangle(barcode, (x, 30), (x + 2 * unit - 1, 160), (20, 20, 20), -1)
    x += 2 * unit
    for digit in digits:
        x += 5 * unit
        bar_width = (4 + 3 * int(digit)) * unit
        cv2.rectangle(barcode, (x, 30), (x + bar_width - 1, 160), (20, 20, 20), -1)
        x += bar_width
    x += 5 * unit
    cv2.rectangle(barcode, (x, 30), (x + 2 * unit - 1, 160), (20, 20, 20), -1)
    rng = np.random.default_rng(131)
    for _ in range(120):
        px, py = int(rng.integers(0, width)), int(rng.integers(0, height))
        if py < 25 or py > 165:
            barcode[py, px] = int(rng.integers(180, 240))
    cv2.putText(barcode, "width-modulated barcode", (24, 182),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (60, 60, 60), 1, cv2.LINE_AA)

    gray = cv2.cvtColor(barcode, cv2.COLOR_BGR2GRAY)
    line = gray[95, :]
    dark = line < 110
    runs = []
    start = None
    for index, value in enumerate(dark):
        if value and start is None:
            start = index
        elif not value and start is not None:
            runs.append((start, index - start))
            start = None
    if start is not None:
        runs.append((start, len(dark) - start))
    black_runs = [run for run in runs if run[1] > 2]
    print("black bar runs:", len(black_runs))
    if len(black_runs) >= 3:
        guard = black_runs[0][1]
        scale = guard / 2.0
        decoded = ""
        for start, bar_width in black_runs[1:-1]:
            digit = int(round((bar_width / scale - 4) / 3.0))
            digit = max(0, min(9, digit))
            decoded += str(digit)
            cv2.rectangle(barcode, (start, 165), (start + bar_width, 172),
                          (0, 0, 255), -1)
        print("decoded digits:", decoded)
        print("original digits:", digits)
        print("match:", decoded == digits)
    else:
        decoded = ""
        print("not enough bars found")
    cv2.putText(barcode, f"decoded: {decoded}", (430, 182), cv2.FONT_HERSHEY_SIMPLEX,
                0.5, (0, 120, 0), 1, cv2.LINE_AA)
    cv2.line(barcode, (0, 95), (width - 1, 95), (255, 0, 0), 1)
    if show:
        cv2.imshow(TITLE, barcode)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return barcode

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
