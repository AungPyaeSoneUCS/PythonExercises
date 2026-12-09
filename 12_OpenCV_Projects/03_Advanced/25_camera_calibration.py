"""Advanced 25 - Calibrate a camera from chessboards

Project a 9 x 6 chessboard through a known lens at several poses,
recover the camera matrix with calibrateCamera and undistort a view.

Run:
    python 25_camera_calibration.py
    python 25_camera_calibration.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 25 - Calibrate a camera from chessboards"


def main(path=None, show=True):
    columns, rows = 9, 6
    square = 0.025
    object_template = np.zeros((columns * rows, 3), np.float32)
    object_template[:, :2] = np.mgrid[0:columns, 0:rows].T.reshape(-1, 2) * square
    true_matrix = np.array([[700.0, 0.0, 360.0],
                            [0.0, 700.0, 270.0],
                            [0.0, 0.0, 1.0]])
    true_distortion = np.array([-0.24, 0.07, 0.0012, -0.0007, 0.0])
    poses = [((0.10, 0.15, 0.02), (-0.09, -0.06, 0.62)),
             ((-0.12, 0.08, 0.10), (-0.05, -0.02, 0.58)),
             ((0.18, -0.10, -0.06), (-0.12, -0.08, 0.70)),
             ((-0.06, 0.20, 0.04), (-0.08, -0.05, 0.55)),
             ((0.22, 0.05, 0.12), (-0.10, -0.04, 0.66)),
             ((-0.16, -0.14, -0.03), (-0.06, -0.07, 0.60))]
    object_points, image_points = [], []
    for rotation, translation in poses:
        rvec = np.float32([rotation])
        tvec = np.float32([translation])
        projected, _ = cv2.projectPoints(object_template, rvec, tvec,
                                         true_matrix, true_distortion)
        object_points.append(object_template.copy())
        image_points.append(projected.reshape(-1, 1, 2))
    rms, camera_matrix, distortion, rvecs, tvecs = cv2.calibrateCamera(
        object_points, image_points, (720, 540), None, None)
    print("reprojection RMS:", round(float(rms), 4), "pixels")
    print("true focal length: 700.0   estimated:",
          round(float((camera_matrix[0, 0] + camera_matrix[1, 1]) / 2), 2))
    print("estimated distortion:", np.round(distortion.ravel(), 4))

    board = np.full((rows * 40, columns * 40), 255, np.uint8)
    for row in range(rows):
        for col in range(columns):
            if (row + col) % 2 == 0:
                cv2.rectangle(board, (col * 40, row * 40),
                              ((col + 1) * 40, (row + 1) * 40), 0, -1)
    board = cv2.cvtColor(board, cv2.COLOR_GRAY2BGR)
    board_points = np.float32([[0, 0], [columns * 40 - 1, 0],
                               [columns * 40 - 1, rows * 40 - 1], [0, rows * 40 - 1]])
    first_pose = image_points[0].reshape(-1, 2)
    corners = np.float32([first_pose[0], first_pose[columns - 1],
                          first_pose[-1], first_pose[-columns]])
    view = cv2.getPerspectiveTransform(board_points, corners)
    warped = cv2.warpPerspective(board, view, (720, 540), borderValue=(70, 70, 70))
    undistorted = cv2.undistort(warped, camera_matrix, distortion)
    panel = side_by_side(caption(warped, "Distorted chessboard"),
                         caption(undistorted, "Undistorted"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return undistorted

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
