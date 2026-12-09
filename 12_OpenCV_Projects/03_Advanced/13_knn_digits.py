"""Advanced 13 - Nearest-neighbour digit classifier

Render many small digit images, describe each one as a normalised
20 x 20 patch and classify new digits by nearest neighbour.

Run:
    python 13_knn_digits.py
    python 13_knn_digits.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 13 - Nearest-neighbour digit classifier"


def main(path=None, show=True):
    FONTS = [cv2.FONT_HERSHEY_SIMPLEX, cv2.FONT_HERSHEY_DUPLEX,
             cv2.FONT_HERSHEY_COMPLEX, cv2.FONT_HERSHEY_TRIPLEX,
             cv2.FONT_HERSHEY_PLAIN]

    def render_digit(digit, font, scale, thickness, dx, dy):
        canvas = np.full((56, 56), 255, np.uint8)
        text = str(digit)
        size, _ = cv2.getTextSize(text, font, scale, thickness)
        x = (56 - size[0]) // 2 + dx
        y = (56 + size[1]) // 2 + dy
        cv2.putText(canvas, text, (x, y), font, scale, 0, thickness, cv2.LINE_AA)
        return canvas

    def describe(canvas):
        binary = (canvas < 128).astype(np.uint8)
        ys, xs = np.nonzero(binary)
        if len(xs) == 0:
            return np.zeros(400, np.float32)
        crop = binary[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        factor = 16.0 / max(crop.shape)
        resized = cv2.resize(crop,
                             (max(1, int(crop.shape[1] * factor)),
                              max(1, int(crop.shape[0] * factor))),
                             interpolation=cv2.INTER_AREA)
        patch = np.zeros((20, 20), np.float32)
        y0 = (20 - resized.shape[0]) // 2
        x0 = (20 - resized.shape[1]) // 2
        patch[y0:y0 + resized.shape[0], x0:x0 + resized.shape[1]] = resized
        return patch.ravel()

    rng = np.random.default_rng(31)
    train_x, train_y = [], []
    for digit in range(10):
        for font in FONTS:
            for scale in (0.8, 1.0, 1.2):
                for thickness in (1, 2):
                    for dx, dy in ((-2, 0), (0, 0), (2, 2)):
                        canvas = render_digit(digit, font, scale, thickness, dx, dy)
                        train_x.append(describe(canvas))
                        train_y.append(digit)
    train_x = np.array(train_x, np.float32)
    train_y = np.array(train_y, np.int32)
    print("training samples:", len(train_x), " feature length:", train_x.shape[1])

    test_digits, test_images = [], []
    for index in range(20):
        digit = index % 10
        canvas = render_digit(digit, int(rng.choice(FONTS)), 1.1,
                              1, int(rng.integers(-3, 4)), int(rng.integers(-3, 4)))
        test_digits.append(digit)
        test_images.append(canvas)
    predictions = []
    correct = 0
    for digit, canvas in zip(test_digits, test_images):
        feature = describe(canvas)
        distances = np.sum((train_x - feature) ** 2, axis=1)
        prediction = int(train_y[int(np.argmin(distances))])
        predictions.append(prediction)
        correct += int(prediction == digit)
    print(f"test accuracy: {correct}/{len(test_digits)} = {correct / len(test_digits):.0%}")

    tile_w, tile_h = 118, 132
    sheet = np.full((4 * tile_h, 5 * tile_w, 3), 250, np.uint8)
    for index, (digit, canvas, prediction) in enumerate(zip(test_digits, test_images, predictions)):
        row, col = divmod(index, 5)
        x0, y0 = col * tile_w, row * tile_h
        sheet[y0 + 12:y0 + 12 + 56, x0 + 31:x0 + 31 + 56] = cv2.cvtColor(canvas, cv2.COLOR_GRAY2BGR)
        colour = (0, 130, 0) if prediction == digit else (0, 0, 200)
        cv2.putText(sheet, f"true {digit}  predict {prediction}", (x0 + 8, y0 + 92),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.47, colour, 1, cv2.LINE_AA)
        cv2.rectangle(sheet, (x0 + 2, y0 + 2), (x0 + tile_w - 3, y0 + tile_h - 3),
                      (215, 215, 215), 1)
    cv2.putText(sheet, "Nearest-neighbour digit classifier", (12, sheet.shape[0] - 12),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (40, 40, 40), 1, cv2.LINE_AA)
    if show:
        cv2.imshow(TITLE, sheet)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return sheet

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
