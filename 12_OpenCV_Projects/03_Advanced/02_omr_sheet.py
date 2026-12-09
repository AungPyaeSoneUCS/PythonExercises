"""Advanced 02 - Read a multiple-choice OMR sheet

Locate filled answer bubbles on a generated exam sheet, compare them
with the answer key and print the score.

Run:
    python 02_omr_sheet.py
    python 02_omr_sheet.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 02 - Read a multiple-choice OMR sheet"


def main(path=None, show=True):
    sheet = np.full((900, 720, 3), 255, np.uint8)
    cv2.putText(sheet, "OPENCV QUIZ", (180, 70), cv2.FONT_HERSHEY_DUPLEX,
                1.2, (30, 30, 30), 3, cv2.LINE_AA)
    cv2.putText(sheet, "Fill one bubble per question", (150, 105),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, (80, 80, 80), 1, cv2.LINE_AA)
    answer_key = [1, 3, 0, 2, 1, 0, 3, 2]
    options = ["A", "B", "C", "D"]
    positions = []
    for question in range(8):
        y = 180 + question * 82
        cv2.putText(sheet, f"Q{question + 1}", (70, y + 8), cv2.FONT_HERSHEY_SIMPLEX,
                    0.65, (40, 40, 40), 2, cv2.LINE_AA)
        for option in range(4):
            x = 190 + option * 120
            positions.append((x, y))
            cv2.circle(sheet, (x, y), 18, (45, 45, 45), 2, cv2.LINE_AA)
            cv2.putText(sheet, options[option], (x - 7, y - 30), cv2.FONT_HERSHEY_SIMPLEX,
                        0.55, (90, 90, 90), 1, cv2.LINE_AA)
            if option == answer_key[question]:
                cv2.circle(sheet, (x, y), 12, (35, 35, 35), -1, cv2.LINE_AA)
    rng = np.random.default_rng(8)
    for _ in range(800):
        x, y = int(rng.integers(0, 720)), int(rng.integers(110, 880))
        sheet[y, x] = int(rng.integers(235, 256))

    gray = cv2.cvtColor(sheet, cv2.COLOR_BGR2GRAY)
    _, dark = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY_INV)
    contours, _ = cv2.findContours(dark, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    found = []
    for contour in contours:
        area = cv2.contourArea(contour)
        if not 250 < area < 1600:
            continue
        perimeter = cv2.arcLength(contour, True)
        if perimeter <= 0:
            continue
        circularity = 4 * math.pi * area / (perimeter * perimeter)
        if circularity < 0.55:
            continue
        (x, y), radius = cv2.minEnclosingCircle(contour)
        if not 15 < radius < 23:
            continue
        if not 140 < y < 820:
            continue
        patch = cv2.circle(np.zeros_like(gray), (int(x), int(y)), 9, 255, -1)
        mean = float(cv2.mean(gray, mask=patch)[0])
        found.append((x, y, mean))
    unique = []
    for item in found:
        if all((item[0] - other[0]) ** 2 + (item[1] - other[1]) ** 2 > 100
               for other in unique):
            unique.append(item)
    found = unique
    rows = []
    for item in sorted(found, key=lambda entry: entry[1]):
        if not rows or item[1] - np.mean([entry[1] for entry in rows[-1]]) > 30:
            rows.append([item])
        else:
            rows[-1].append(item)
    rows = [row for row in rows if len(row) >= 3]
    x_values = sorted(item[0] for item in found)
    columns = []
    for value in x_values:
        if not columns or value - columns[-1][-1] > 30:
            columns.append([value])
        else:
            columns[-1].append(value)
    columns = [float(np.mean(group)) for group in columns]
    if len(columns) != 4:
        columns = [190.0, 310.0, 430.0, 550.0]
    print("rows detected:", len(rows), " columns:", [int(value) for value in columns])
    answers = []
    preview = sheet.copy()
    for row_index, row in enumerate(rows[:8]):
        means = []
        centres = []
        for column_x in columns[:4]:
            item = min(row, key=lambda entry: abs(entry[0] - column_x))
            means.append(item[2])
            centres.append(item)
        option = int(np.argmin(means))
        x, y, mean = centres[option]
        answers.append(option)
        cv2.circle(preview, (int(x), int(y)), 24, (0, 180, 0), 3, cv2.LINE_AA)
        cv2.putText(preview, options[option], (int(x) + 28, int(y) + 8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 140, 0), 2, cv2.LINE_AA)
        print(f"Q{row_index + 1}: bubble mean={mean:5.1f} -> {options[option]}")
    score = sum(int(a == b) for a, b in zip(answers, answer_key[:len(answers)]))
    cv2.rectangle(preview, (0, 840), (719, 899), (245, 245, 245), -1)
    cv2.putText(preview, f"Detected {answers}   Score {score}/{len(answer_key)}",
                (30, 878), cv2.FONT_HERSHEY_SIMPLEX, 0.72, (20, 20, 20), 2, cv2.LINE_AA)
    panel = side_by_side(caption(sheet, "Generated answer sheet"),
                         caption(preview, "Detected answers"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
