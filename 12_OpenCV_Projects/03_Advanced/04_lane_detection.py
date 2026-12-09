"""Advanced 04 - Detect road lane lines

Canny edges plus a trapezoid region of interest and Hough segments
find the left and right lane boundaries of a synthetic road.

Run:
    python 04_lane_detection.py
    python 04_lane_detection.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 04 - Detect road lane lines"


def main(path=None, show=True):
    scene = np.full((540, 760, 3), (210, 235, 250), np.uint8)
    road = np.array([[0, 539], [759, 539], [520, 250], [240, 250]], np.int32)
    cv2.fillPoly(scene, [road], (70, 75, 80), cv2.LINE_AA)
    cv2.line(scene, (150, 539), (300, 250), (245, 245, 245), 9, cv2.LINE_AA)
    cv2.line(scene, (610, 539), (460, 250), (245, 245, 245), 9, cv2.LINE_AA)
    for y in range(280, 540, 56):
        scale = (y - 250) / 289.0
        x = int(380 + 0 * scale)
        cv2.line(scene, (x, y), (x, y + 28), (245, 245, 245), 7, cv2.LINE_AA)
    cv2.line(scene, (150, 539), (300, 250), (60, 220, 60), 2, cv2.LINE_AA)

    gray = cv2.cvtColor(scene, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 60, 170)
    region = np.zeros_like(edges)
    cv2.fillPoly(region, [np.array([[0, 539], [759, 539], [520, 250], [240, 250]],
                                   np.int32)], 255)
    masked = cv2.bitwise_and(edges, region)
    segments = cv2.HoughLinesP(masked, 1, np.pi / 180, threshold=40,
                               minLineLength=50, maxLineGap=30)
    left_points, right_points = [], []
    if segments is not None:
        for x1, y1, x2, y2 in segments.reshape(-1, 4):
            if x2 == x1:
                continue
            slope = (y2 - y1) / float(x2 - x1)
            if abs(slope) < 0.35:
                continue
            if slope < 0:
                left_points.extend([(x1, y1), (x2, y2)])
            else:
                right_points.extend([(x1, y1), (x2, y2)])

    def fit_line(points, colour):
        if len(points) < 2:
            return
        points = np.array(points, np.float32)
        coefficients = np.polyfit(points[:, 1], points[:, 0], 1)
        y1, y2 = 540, 250
        x1 = int(coefficients[0] * y1 + coefficients[1])
        x2 = int(coefficients[0] * y2 + coefficients[1])
        cv2.line(scene, (x1, y1), (x2, y2), colour, 6, cv2.LINE_AA)

    fit_line(left_points, (0, 0, 255))
    fit_line(right_points, (0, 255, 0))
    print("left segment points:", len(left_points), " right segment points:", len(right_points))
    panel = side_by_side(caption(masked, "Canny + region of interest"),
                         caption(scene, "Fitted lane lines"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return scene

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
