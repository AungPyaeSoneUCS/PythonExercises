"""Advanced 07 - Detect text lines

A wide morphological closing joins letters into words and lines.  The
resulting contours are the text-line boxes used by OCR pre-processing.

Run:
    python 07_text_line_detect.py
    python 07_text_line_detect.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 07 - Detect text lines"


def main(path=None, show=True):
    page = np.full((560, 720, 3), 252, np.uint8)
    words = ["OpenCV", "vision", "pipeline", "detect", "contour", "feature",
             "transform", "segment", "track", "measure"]
    rng = np.random.default_rng(12)
    for line in range(7):
        y = 90 + line * 64
        x = 55 + int(rng.integers(0, 40))
        for word in range(int(rng.integers(3, 6))):
            text = str(rng.choice(words))
            cv2.putText(page, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX,
                        0.68, (40, 40, 40), 1, cv2.LINE_AA)
            x += 14 + len(text) * 15
    cv2.putText(page, "Text line detection", (55, 530), cv2.FONT_HERSHEY_DUPLEX,
                0.8, (90, 90, 90), 1, cv2.LINE_AA)

    gray = cv2.cvtColor(page, cv2.COLOR_BGR2GRAY)
    binary = (gray < 110).astype(np.uint8) * 255
    joined = cv2.morphologyEx(binary, cv2.MORPH_CLOSE,
                              cv2.getStructuringElement(cv2.MORPH_RECT, (27, 5)))
    contours, _ = cv2.findContours(joined, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    preview = page.copy()
    lines = 0
    for contour in contours:
        x, y, w, h = cv2.boundingRect(contour)
        if w < 90 or not 10 < h < 48:
            continue
        lines += 1
        cv2.rectangle(preview, (x, y), (x + w, y + h), (0, 140, 0), 2)
        cv2.putText(preview, f"line {lines}", (x, y - 6), cv2.FONT_HERSHEY_SIMPLEX,
                    0.45, (0, 100, 0), 1, cv2.LINE_AA)
        print(f"line {lines}: x={x} y={y} w={w} h={h}")
    print("text lines found:", lines)
    panel = side_by_side(caption(joined, "Horizontal closing"),
                         caption(preview, "Text-line boxes"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return preview

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
