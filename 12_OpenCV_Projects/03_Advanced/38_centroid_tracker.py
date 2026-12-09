"""Advanced 38 - Assign stable IDs with a centroid tracker

Each detection is matched to an existing track by nearest centroid.  A
simple distance gate keeps IDs stable and removes lost objects.

Run:
    python 38_centroid_tracker.py
    python 38_centroid_tracker.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 38 - Assign stable IDs with a centroid tracker"


def main(path=None, show=True):
    class CentroidTracker:
        def __init__(self, max_distance=70, max_missing=8):
            self.max_distance = max_distance
            self.max_missing = max_missing
            self.next_id = 1
            self.objects = {}
            self.missing = {}

        def update(self, rectangles):
            centres = np.array([(x + w / 2.0, y + h / 2.0) for x, y, w, h in rectangles])
            if len(centres) == 0:
                for identity in list(self.objects):
                    self.missing[identity] += 1
                    if self.missing[identity] > self.max_missing:
                        del self.objects[identity]
                        del self.missing[identity]
                return {}
            if not self.objects:
                for centre in centres:
                    self.objects[self.next_id] = centre
                    self.missing[self.next_id] = 0
                    self.next_id += 1
                return dict(self.objects)
            identities = list(self.objects)
            old = np.array([self.objects[i] for i in identities])
            used_rows, used_cols = set(), set()
            assignments = {}
            distances = np.linalg.norm(old[:, None, :] - centres[None, :, :], axis=2)
            for _ in range(min(len(identities), len(centres))):
                row, col = np.unravel_index(np.argmin(distances), distances.shape)
                if distances[row, col] > self.max_distance:
                    break
                if row in used_rows or col in used_cols:
                    distances[row, col] = 1e9
                    continue
                assignments[identities[row]] = centres[col]
                used_rows.add(row)
                used_cols.add(col)
                distances[row, :] = 1e9
                distances[:, col] = 1e9
            for identity in identities:
                if identity in assignments:
                    self.objects[identity] = assignments[identity]
                    self.missing[identity] = 0
                else:
                    self.missing[identity] += 1
                    if self.missing[identity] > self.max_missing:
                        del self.objects[identity]
                        del self.missing[identity]
            for col in range(len(centres)):
                if col not in used_cols:
                    self.objects[self.next_id] = centres[col]
                    self.missing[self.next_id] = 0
                    self.next_id += 1
            return dict(self.objects)

    base = np.full((480, 720, 3), 240, np.uint8)
    rng = np.random.default_rng(101)
    for _ in range(100):
        x, y = int(rng.integers(0, 720)), int(rng.integers(0, 480))
        shade = int(rng.integers(180, 230))
        cv2.rectangle(base, (x, y), (x + int(rng.integers(8, 30)),
                                     y + int(rng.integers(8, 30))), (shade, shade, shade), -1)
    tracker = CentroidTracker()
    colours = [(40, 40, 220), (60, 190, 60), (230, 120, 40), (180, 60, 200)]
    last = base
    for index in range(30):
        frame = base.copy()
        rectangles = []
        for object_index in range(3 if index < 10 else 4):
            offset = object_index * 160
            x = 40 + offset + int(35 * math.sin(index * 0.25 + object_index))
            y = 110 + object_index * 75 + int(30 * math.cos(index * 0.3 + object_index))
            rectangles.append((x, y, 58, 58))
        for x, y, w, h in rectangles:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (120, 120, 120), -1)
        tracks = tracker.update(rectangles)
        for identity, centre in tracks.items():
            colour = colours[(identity - 1) % len(colours)]
            cx, cy = int(centre[0]), int(centre[1])
            cv2.circle(frame, (cx, cy), 6, colour, -1, cv2.LINE_AA)
            cv2.putText(frame, f"ID {identity}", (cx - 22, cy - 12),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, colour, 2, cv2.LINE_AA)
        last = frame
    print("active tracks:", sorted(tracker.objects))
    panel = side_by_side(caption(base, "Background"), caption(last, "Assigned identities"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return last

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
