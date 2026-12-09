"""Advanced 49 - Generate and decode a QR code

The QR encoder creates a code, the project warps it into a scene and
QRCodeDetector finds its corners and reads the payload.

Run:
    python 49_qr_roundtrip.py
    python 49_qr_roundtrip.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 49 - Generate and decode a QR code"


def main(path=None, show=True):
    encoder = cv2.QRCodeEncoder_create()
    payload = "OpenCV 150 projects"
    code = encoder.encode(payload)
    code = cv2.copyMakeBorder(code, 4, 4, 4, 4, cv2.BORDER_CONSTANT, value=255)
    code = cv2.resize(code, (260, 260), interpolation=cv2.INTER_NEAREST)
    code = cv2.cvtColor(code, cv2.COLOR_GRAY2BGR)
    scene = np.full((540, 760, 3), (225, 230, 235), np.uint8)
    rng = np.random.default_rng(151)
    for _ in range(70):
        x, y = int(rng.integers(0, 760)), int(rng.integers(0, 540))
        cv2.circle(scene, (x, y), int(rng.integers(3, 14)),
                   tuple(int(v) for v in rng.integers(190, 235, 3)), -1)
    destination = np.float32([[120, 90], [610, 140], [580, 470], [150, 450]])
    source = np.float32([[0, 0], [259, 0], [259, 259], [0, 259]])
    matrix = cv2.getPerspectiveTransform(source, destination)
    warped = cv2.warpPerspective(code, matrix, (760, 540), borderValue=(255, 255, 255))
    mask = cv2.warpPerspective(np.full((260, 260), 255, np.uint8), matrix, (760, 540))
    scene[mask > 100] = warped[mask > 100]
    detector = cv2.QRCodeDetector()
    text, points, _ = detector.detectAndDecode(scene)
    print("payload encoded:", payload)
    print("payload decoded:", repr(text))
    preview = scene.copy()
    if points is not None:
        cv2.polylines(preview, [points.astype(np.int32)], True, (0, 200, 0), 3, cv2.LINE_AA)
        for point in points.reshape(-1, 2):
            cv2.circle(preview, (int(point[0]), int(point[1])), 6, (0, 0, 255), -1)
    cv2.putText(preview, f"decoded: {text}", (24, 520), cv2.FONT_HERSHEY_SIMPLEX,
                0.65, (30, 30, 30), 2, cv2.LINE_AA)
    panel = side_by_side(caption(code, "Generated QR"), caption(preview, "Detected in scene"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
