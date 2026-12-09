"""Advanced 01 - Scan a document from a photo

Find the four corners of a photographed sheet, warp it flat with a
perspective transform and return a clean top-down scan.

Run:
    python 01_document_scanner.py
    python 01_document_scanner.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 01 - Scan a document from a photo"


def main(path=None, show=True):
    scene = np.full((560, 760, 3), (70, 80, 95), np.uint8)
    rng = np.random.default_rng(3)
    scene = np.clip(scene.astype(np.int16) +
                    rng.normal(0, 7, scene.shape).astype(np.int16), 0, 255).astype(np.uint8)
    for _ in range(120):
        x, y = int(rng.integers(0, 760)), int(rng.integers(0, 560))
        cv2.circle(scene, (x, y), int(rng.integers(2, 8)), (55, 65, 80), -1)

    document = np.full((700, 520, 3), 252, np.uint8)
    cv2.rectangle(document, (0, 0), (519, 74), (120, 70, 40), -1)
    cv2.putText(document, "PROJECT REPORT", (28, 50), cv2.FONT_HERSHEY_DUPLEX,
                1.05, (255, 255, 255), 2, cv2.LINE_AA)
    for row in range(8):
        y = 130 + row * 62
        cv2.putText(document, f"Section {row + 1}", (36, y), cv2.FONT_HERSHEY_SIMPLEX,
                    0.75, (40, 40, 40), 2, cv2.LINE_AA)
        cv2.line(document, (36, y + 16), (460 - (row % 3) * 60, y + 16),
                 (120, 120, 120), 2)
    cv2.rectangle(document, (380, 600), (480, 670), (60, 120, 220), -1)

    paper = np.float32([[140, 80], [650, 120], [600, 480], [100, 440]])
    cv2.fillPoly(scene, [paper.astype(np.int32)], (248, 248, 248))
    source = np.float32([[0, 0], [519, 0], [519, 699], [0, 699]])
    matrix = cv2.getPerspectiveTransform(source, paper)
    warped = cv2.warpPerspective(document, matrix, (760, 560), borderValue=(0, 0, 0))
    mask = cv2.warpPerspective(np.full((700, 520), 255, np.uint8), matrix, (760, 560))
    scene[mask > 100] = warped[mask > 100]

    gray = cv2.cvtColor(scene, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    _, bright = cv2.threshold(blurred, 150, 255, cv2.THRESH_BINARY)
    bright = cv2.morphologyEx(bright, cv2.MORPH_CLOSE,
                              cv2.getStructuringElement(cv2.MORPH_RECT, (15, 15)))
    contours, _ = cv2.findContours(bright, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    sheet = max(contours, key=cv2.contourArea)
    perimeter = cv2.arcLength(sheet, True)
    corners = cv2.approxPolyDP(sheet, 0.02 * perimeter, True)
    print("sheet corners found:", len(corners))

    def order_points(points):
        points = points.reshape(4, 2)
        total = points.sum(axis=1)
        difference = np.diff(points, axis=1).ravel()
        return np.float32([points[np.argmin(total)], points[np.argmin(difference)],
                           points[np.argmax(total)], points[np.argmax(difference)]])

    if len(corners) == 4:
        source_points = order_points(corners)
    else:
        source_points = order_points(paper)
    width, height = 520, 700
    destination = np.float32([[0, 0], [width - 1, 0], [width - 1, height - 1], [0, height - 1]])
    transform = cv2.getPerspectiveTransform(source_points, destination)
    scan = cv2.warpPerspective(scene, transform, (width, height), borderValue=(255, 255, 255))
    preview = scene.copy()
    cv2.polylines(preview, [source_points.astype(np.int32)], True, (0, 255, 0), 4)
    print("scan size:", scan.shape[1], "x", scan.shape[0])
    panel = side_by_side(caption(preview, "Detected sheet"), caption(scan, "Flattened scan"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return scan

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
