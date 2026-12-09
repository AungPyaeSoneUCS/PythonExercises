"""Advanced 33 - Smooth a measurement with a Kalman filter

A constant-velocity Kalman filter fuses a noisy position measurement
with its own prediction, producing a much smoother track.

Run:
    python 33_kalman_filter.py
    python 33_kalman_filter.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 33 - Smooth a measurement with a Kalman filter"


def main(path=None, show=True):
    canvas = np.full((420, 720, 3), 250, np.uint8)
    rng = np.random.default_rng(81)
    kalman = cv2.KalmanFilter(4, 2)
    kalman.transitionMatrix = np.array([[1, 0, 1, 0],
                                        [0, 1, 0, 1],
                                        [0, 0, 1, 0],
                                        [0, 0, 0, 1]], np.float32)
    kalman.measurementMatrix = np.array([[1, 0, 0, 0],
                                         [0, 1, 0, 0]], np.float32)
    kalman.processNoiseCov = np.eye(4, dtype=np.float32) * 0.02
    kalman.measurementNoiseCov = np.eye(2, dtype=np.float32) * 18.0
    kalman.errorCovPost = np.eye(4, dtype=np.float32)
    kalman.statePost = np.array([[40], [210], [16], [0]], np.float32)
    truth, measured, filtered = [], [], []
    for step in range(40):
        x = 40 + 16 * step
        y = 210 + 80 * math.sin(step * 0.25)
        truth.append((x, y))
        noisy = (x + rng.normal(0, 9), y + rng.normal(0, 9))
        measured.append(noisy)
        kalman.predict()
        corrected = kalman.correct(np.array([[noisy[0]], [noisy[1]]], np.float32))
        state = corrected.ravel()
        filtered.append((float(state[0]), float(state[1])))
    for first, second in zip(truth[:-1], truth[1:]):
        cv2.line(canvas, (int(first[0]), int(first[1])), (int(second[0]), int(second[1])),
                 (210, 210, 210), 2, cv2.LINE_AA)
    for point in measured:
        cv2.circle(canvas, (int(point[0]), int(point[1])), 3, (60, 60, 220), -1, cv2.LINE_AA)
    for first, second in zip(filtered[:-1], filtered[1:]):
        cv2.line(canvas, (int(first[0]), int(first[1])), (int(second[0]), int(second[1])),
                 (0, 150, 0), 3, cv2.LINE_AA)
    error = math.sqrt(np.mean([(f[0] - t[0]) ** 2 + (f[1] - t[1]) ** 2
                               for f, t in zip(filtered, truth)]))
    cv2.putText(canvas, "grey = truth   red = measured   green = Kalman",
                (18, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (40, 40, 40), 1, cv2.LINE_AA)
    cv2.putText(canvas, f"filtered RMS error: {error:.1f} pixels",
                (18, 400), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 120, 0), 1, cv2.LINE_AA)
    print("filtered RMS error:", round(error, 2), "pixels")
    if show:
        cv2.imshow(TITLE, canvas)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return canvas

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
