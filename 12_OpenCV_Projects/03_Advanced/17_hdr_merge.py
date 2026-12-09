"""Advanced 17 - Merge bracketed exposures

Three exposures of the same scene are fused with MergeMertens, which
keeps detail from the dark and bright frames without manual blending.

Run:
    python 17_hdr_merge.py
    python 17_hdr_merge.py C:/photos/your_photo.jpg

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

TITLE = "Advanced 17 - Merge bracketed exposures"


def main(path=None, show=True):
    image = sample_image()
    exposures = [cv2.convertScaleAbs(image, alpha=0.45, beta=0),
                 image.copy(),
                 cv2.convertScaleAbs(image, alpha=1.55, beta=-95)]
    merge = cv2.createMergeMertens()
    fused = merge.process(exposures)
    fused = np.clip(fused * 255, 0, 255).astype(np.uint8)
    for index, exposure in enumerate(exposures):
        print(f"exposure {index + 1}: mean={exposure.mean():5.1f}")
    print("fused image: mean=", round(float(fused.mean()), 1))
    panel = side_by_side(caption(exposures[0], "Underexposed"),
                         caption(exposures[1], "Normal"),
                         caption(exposures[2], "Overexposed"),
                         caption(fused, "Mertens fusion"))
    if show:
        cv2.imshow(TITLE, panel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return fused

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
