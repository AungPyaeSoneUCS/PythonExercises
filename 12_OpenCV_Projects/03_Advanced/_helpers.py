"""Shared helpers for the OpenCV project folders.

Every project runs on its own and never needs a downloaded image:

    python 01_load_and_show.py
    python 01_load_and_show.py C:\\photos\\cat.jpg

If no (readable) path is given, a colourful built-in test card is used.
Each project has a ``main(path=None, show=True)`` function that returns
the processed image.  Passing ``show=False`` keeps everything headless,
which is how all 150 projects are smoke-tested.
"""

from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
OUTPUT_DIR = HERE / "output"


def sample_image(width=720, height=540):
    """Draw a bright test card with gradients, shapes and text."""
    image = np.zeros((height, width, 3), np.uint8)

    # Smooth left-to-right gradient (deep blue -> warm sky).
    xs = np.linspace(0.0, 1.0, width, dtype=np.float32)
    left = np.array([150, 70, 30], np.float32)     # BGR
    right = np.array([70, 190, 235], np.float32)   # BGR
    row = left[None, :] * (1.0 - xs[:, None]) + right[None, :] * xs[:, None]
    image[:] = row.astype(np.uint8)[None, :, :]

    # Gentle darkening towards the bottom so thresholding has variety.
    shade = np.linspace(1.05, 0.55, height, dtype=np.float32)[:, None, None]
    image = np.clip(image.astype(np.float32) * shade, 0, 255).astype(np.uint8)

    # Sun with a soft double ring.
    sun = (int(width * 0.80), int(height * 0.18))
    cv2.circle(image, sun, int(height * 0.10), (40, 215, 255), -1, cv2.LINE_AA)
    cv2.circle(image, sun, int(height * 0.13), (90, 235, 255), 3, cv2.LINE_AA)

    # Rolling hills along the bottom.
    hills = np.array(
        [
            [0, height], [0, int(height * 0.72)], [int(width * 0.22), int(height * 0.58)],
            [int(width * 0.42), int(height * 0.76)], [int(width * 0.62), int(height * 0.55)],
            [int(width * 0.84), int(height * 0.70)], [width, int(height * 0.62)],
            [width, height],
        ],
        np.int32,
    )
    cv2.fillPoly(image, [hills], (95, 150, 55), cv2.LINE_AA)
    cv2.polylines(image, [hills], False, (60, 105, 35), 3, cv2.LINE_AA)

    # Foreground shapes: red square, cyan disc, green triangle, white card.
    cv2.rectangle(image, (70, 330), (200, 460), (55, 60, 220), -1, cv2.LINE_AA)
    cv2.circle(image, (295, 395), 68, (235, 220, 45), -1, cv2.LINE_AA)
    triangle = np.array([[405, 462], [495, 310], [585, 462]], np.int32)
    cv2.fillPoly(image, [triangle], (75, 205, 100), cv2.LINE_AA)
    cv2.rectangle(image, (640, 350), (700, 460), (245, 245, 245), -1)
    cv2.putText(image, "cv2", (648, 415), cv2.FONT_HERSHEY_DUPLEX, 1.05,
                (30, 70, 200), 2, cv2.LINE_AA)

    # Headline text and a thin frame.
    cv2.putText(image, "OpenCV", (40, 85), cv2.FONT_HERSHEY_DUPLEX, 1.9,
                (255, 255, 255), 3, cv2.LINE_AA)
    cv2.putText(image, "sample test card", (44, 122), cv2.FONT_HERSHEY_SIMPLEX,
                0.75, (235, 235, 235), 2, cv2.LINE_AA)
    cv2.rectangle(image, (0, 0), (width - 1, height - 1), (255, 255, 255), 3)
    return image


def _imread_unicode(path):
    """cv2.imread fails on some non-ASCII Windows paths; decode bytes instead."""
    try:
        data = np.fromfile(str(path), dtype=np.uint8)
    except OSError:
        return None
    if data.size == 0:
        return None
    return cv2.imdecode(data, cv2.IMREAD_COLOR)


def load_image(path=None, width=720, height=540):
    """Load ``path`` if possible, otherwise return the built-in sample card."""
    if path:
        image = _imread_unicode(path)
        if image is not None:
            return image
        print(f"[warn] could not read {path!r}, using the sample image instead")
    return sample_image(width, height)


def caption(image, text):
    """Return a copy with a translucent caption bar along the bottom."""
    out = image.copy()
    if out.ndim == 2:
        out = cv2.cvtColor(out, cv2.COLOR_GRAY2BGR)
    h, w = out.shape[:2]
    bar = out.copy()
    cv2.rectangle(bar, (0, h - 36), (w, h), (25, 25, 25), -1)
    out = cv2.addWeighted(bar, 0.55, out, 0.45, 0)
    cv2.putText(out, text, (12, h - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                (255, 255, 255), 1, cv2.LINE_AA)
    return out


def side_by_side(*images, gap=10, background=(245, 245, 245)):
    """Join images horizontally (grey images are converted to BGR first)."""
    if not images:
        raise ValueError("side_by_side needs at least one image")
    prepared = []
    for image in images:
        if image is None:
            continue
        if image.ndim == 2:
            image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
        elif image.shape[2] == 4:
            image = cv2.cvtColor(image, cv2.COLOR_BGRA2BGR)
        prepared.append(image)
    height = max(image.shape[0] for image in prepared)
    strip = np.full((height, gap, 3), background, np.uint8)
    parts = []
    for index, image in enumerate(prepared):
        if image.shape[0] < height:
            pad = np.full((height - image.shape[0], image.shape[1], 3),
                          background, np.uint8)
            image = np.vstack([image, pad])
        parts.append(image)
        if index != len(prepared) - 1:
            parts.append(strip)
    return np.hstack(parts)


def show(title, image, delay=0):
    """Show an image and wait for a key (delay=0) or a number of ms."""
    cv2.imshow(title, image)
    cv2.waitKey(delay)
    if delay == 0:
        cv2.destroyAllWindows()


def save_output(filename, image):
    """Save an image inside this folder's ``output`` directory."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    path = OUTPUT_DIR / filename
    cv2.imwrite(str(path), image)
    print(f"Saved: {path}")
    return path
