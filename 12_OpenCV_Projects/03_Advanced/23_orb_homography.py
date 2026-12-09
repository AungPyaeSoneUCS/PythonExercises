"""Advanced 23 - Find an object with ORB and homography

Match ORB descriptors between an object and a cluttered scene, then use
RANSAC homography to draw the object's outline in the scene.

Run:
    python 23_orb_homography.py
    python 23_orb_homography.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 23 - Find an object with ORB and homography"


def main(path=None, show=True):
    object_image = load_image(path)
    scene = np.full((650, 900, 3), (55, 60, 70), np.uint8)
    rng = np.random.default_rng(51)
    for _ in range(80):
        x, y = int(rng.integers(0, 900)), int(rng.integers(0, 650))
        cv2.circle(scene, (x, y), int(rng.integers(4, 16)),
                   tuple(int(v) for v in rng.integers(70, 160, 3)), -1)
    source = np.float32([[0, 0], [object_image.shape[1] - 1, 0],
                         [object_image.shape[1] - 1, object_image.shape[0] - 1],
                         [0, object_image.shape[0] - 1]])
    destination = np.float32([[120, 90], [660, 130], [620, 560], [90, 510]])
    homography = cv2.getPerspectiveTransform(source, destination)
    warped = cv2.warpPerspective(object_image, homography, (900, 650))
    mask = cv2.warpPerspective(np.full(object_image.shape[:2], 255, np.uint8),
                               homography, (900, 650))
    scene[mask > 100] = warped[mask > 100]

    orb = cv2.ORB_create(nfeatures=1500)
    keypoints_a, descriptors_a = orb.detectAndCompute(object_image, None)
    keypoints_b, descriptors_b = orb.detectAndCompute(scene, None)
    matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = sorted(matcher.match(descriptors_a, descriptors_b),
                     key=lambda match: match.distance)
    good = [match for match in matches if match.distance < 70][:120]
    print("features:", len(keypoints_a), len(keypoints_b), " good matches:", len(good))
    if len(good) >= 8:
        source_points = np.float32([keypoints_a[m.queryIdx].pt for m in good]).reshape(-1, 1, 2)
        destination_points = np.float32([keypoints_b[m.trainIdx].pt for m in good]).reshape(-1, 1, 2)
        found, inliers = cv2.findHomography(source_points, destination_points,
                                            cv2.RANSAC, 5.0)
    else:
        found, inliers = None, None
    preview = scene.copy()
    if found is not None:
        corners = cv2.perspectiveTransform(source.reshape(-1, 1, 2), found)
        cv2.polylines(preview, [np.int32(corners)], True, (0, 255, 0), 4, cv2.LINE_AA)
        for point in corners.reshape(-1, 2):
            cv2.circle(preview, (int(point[0]), int(point[1])), 7, (0, 0, 255), -1)
        print("homography inliers:", int(inliers.sum()), "of", len(good))
    match_view = cv2.drawMatches(object_image, keypoints_a, scene, keypoints_b,
                                 good[:40], None, flags=0)
    panel = side_by_side(caption(match_view, "ORB matches"),
                         caption(preview, "RANSAC homography"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
