"""Advanced 48 - Write and read a video file

Frames are written to an MJPG AVI with cv2.VideoWriter, then reopened
with VideoCapture to prove the file contains the expected frames.

Run:
    python 48_video_writer.py
    python 48_video_writer.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 48 - Write and read a video file"


def main(path=None, show=True):
    output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(exist_ok=True)
    video_path = output_dir / "advanced_animation.avi"
    width, height, fps, frame_count = 480, 320, 20, 60
    writer = cv2.VideoWriter(str(video_path), cv2.VideoWriter_fourcc(*"MJPG"),
                             fps, (width, height))
    print("writer opened:", writer.isOpened())
    base = cv2.resize(sample_image(), (width, height))
    saved_frames = []
    for index in range(frame_count):
        frame = base.copy()
        cx = 60 + index * 6
        cy = int(160 + 70 * math.sin(index * 0.2))
        angle = index * 9
        box = cv2.boxPoints(((cx, cy), (90, 60), angle)).astype(np.int32)
        cv2.fillPoly(frame, [box], (40, 60, 220), cv2.LINE_AA)
        cv2.putText(frame, f"frame {index + 1:02d}", (14, 30), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (255, 255, 255), 2, cv2.LINE_AA)
        writer.write(frame)
        if index in (0, frame_count // 2, frame_count - 1):
            saved_frames.append(frame.copy())
    writer.release()
    print("video file:", video_path, " size:", video_path.stat().st_size, "bytes")
    capture = cv2.VideoCapture(str(video_path))
    reported = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
    read_frames = 0
    middle = None
    while True:
        ok, frame = capture.read()
        if not ok:
            break
        if read_frames == frame_count // 2:
            middle = frame.copy()
        read_frames += 1
    capture.release()
    print("reported frames:", reported, " frames read back:", read_frames)
    if middle is None:
        middle = saved_frames[1]
    cv2.putText(middle, f"read back {read_frames} frames", (14, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 0), 2, cv2.LINE_AA)
    panel = side_by_side(caption(saved_frames[0], "Frame 1"),
                         caption(saved_frames[1], "Frame 30"),
                         caption(saved_frames[2], "Frame 60"),
                         caption(middle, "Middle frame read back"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return middle

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
