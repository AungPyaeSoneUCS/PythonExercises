"""Advanced 14 - Classify colours by centroids

Define a small palette, convert it to Lab and assign every pixel to the
nearest centroid.  Lab distance matches human colour perception better than BGR.

Run:
    python 14_centroid_colors.py
    python 14_centroid_colors.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 14 - Classify colours by centroids"


def main(path=None, show=True):
    image = sample_image()
    palette = np.array([[40, 40, 200], [60, 180, 60], [200, 80, 40],
                        [40, 200, 220], [200, 60, 180], [220, 220, 220]],
                       np.uint8)
    names = ["red", "green", "blue", "yellow", "magenta", "white"]
    lab_image = cv2.cvtColor(image, cv2.COLOR_BGR2LAB).astype(np.float32)
    lab_palette = cv2.cvtColor(palette.reshape(1, -1, 3), cv2.COLOR_BGR2LAB)
    lab_palette = lab_palette.reshape(-1, 3).astype(np.float32)
    distances = np.linalg.norm(lab_image[:, :, None, :] - lab_palette[None, None, :, :],
                               axis=3)
    labels = np.argmin(distances, axis=2).astype(np.uint8)
    segmented = palette[labels]
    counts = np.bincount(labels.ravel(), minlength=len(palette))
    total = image.shape[0] * image.shape[1]
    print("palette shares:")
    for name, count in zip(names, counts):
        print(f"  {name:<8} {count:7d} pixels  {100 * count / total:5.1f}%")
    legend = np.full((150, 720, 3), 250, np.uint8)
    for index, (name, colour, count) in enumerate(zip(names, palette, counts)):
        y = 22 + index * 22
        cv2.rectangle(legend, (16, y - 12), (46, y + 4), tuple(int(v) for v in colour), -1)
        cv2.putText(legend, f"{name:<8} {100 * count / total:5.1f}%", (60, y + 2),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (30, 30, 30), 1, cv2.LINE_AA)
    panel = side_by_side(caption(image, "Input"), caption(segmented, "Nearest centroid"),
                         caption(legend, "Colour shares"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return segmented

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
