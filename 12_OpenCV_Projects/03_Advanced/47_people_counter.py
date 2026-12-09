"""Advanced 47 - Count people crossing a line

Background subtraction finds moving people and centroid matching keeps
them linked.  A virtual line counts every left-to-right crossing.

Run:
    python 47_people_counter.py
    python 47_people_counter.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 47 - Count people crossing a line"


def main(path=None, show=True):
    base = np.full((480, 720, 3), (225, 228, 232), np.uint8)
    cv2.rectangle(base, (0, 0), (720, 90), (180, 190, 200), -1)
    for x in range(0, 720, 60):
        cv2.line(base, (x, 0), (x, 90), (160, 170, 180), 1)
    cv2.line(base, (360, 0), (360, 480), (60, 120, 220), 2)
    cv2.putText(base, "counting line", (368, 24), cv2.FONT_HERSHEY_SIMPLEX,
                0.5, (60, 120, 220), 1, cv2.LINE_AA)
    subtractor = cv2.createBackgroundSubtractorMOG2(history=90, varThreshold=25,
                                                    detectShadows=False)
    tracks = {}
    next_id = 1
    crossings = 0
    last = base
    for frame_index in range(44):
        frame = base.copy()
        people = [(50 + frame_index * 9, 190), (70 + frame_index * 7, 300),
                  (620 - frame_index * 8, 380)]
        for index, (x, y) in enumerate(people):
            cv2.circle(frame, (x, y - 22), 13, (70, 90, 120), -1, cv2.LINE_AA)
            cv2.rectangle(frame, (x - 15, y - 8), (x + 15, y + 42),
                          (80 + index * 30, 110 + index * 25, 150 + index * 20), -1)
            cv2.line(frame, (x - 8, y + 42), (x - 8, y + 62), (40, 40, 40), 4)
            cv2.line(frame, (x + 8, y + 42), (x + 8, y + 62), (40, 40, 40), 4)
        mask = subtractor.apply(frame)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN,
                                cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        detections = []
        for contour in contours:
            if cv2.contourArea(contour) < 500:
                continue
            x, y, w, h = cv2.boundingRect(contour)
            detections.append((x + w / 2.0, y + h / 2.0))
        used = set()
        for identity in list(tracks):
            px, py = tracks[identity]
            best = None
            for index, (cx, cy) in enumerate(detections):
                if index in used:
                    continue
                distance = math.hypot(cx - px, cy - py)
                if best is None or distance < best[0]:
                    best = (distance, index, cx, cy)
            if best is not None and best[0] < 70:
                distance, index, cx, cy = best
                used.add(index)
                if px < 360 <= cx:
                    crossings += 1
                    print(f"person {identity} crossed at frame {frame_index}")
                tracks[identity] = (cx, cy)
            else:
                del tracks[identity]
        for index, (cx, cy) in enumerate(detections):
            if index not in used:
                tracks[next_id] = (cx, cy)
                next_id += 1
        for identity, (cx, cy) in tracks.items():
            cv2.circle(frame, (int(cx), int(cy)), 30, (0, 160, 0), 2)
            cv2.putText(frame, str(identity), (int(cx) - 8, int(cy) + 6),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 120, 0), 2, cv2.LINE_AA)
        cv2.putText(frame, f"crossings: {crossings}", (16, 450),
                    cv2.FONT_HERSHEY_DUPLEX, 0.9, (30, 30, 30), 2, cv2.LINE_AA)
        last = frame
    print("total crossings:", crossings)
    panel = side_by_side(caption(base, "Empty corridor"), caption(last, "Tracked people"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return last

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
