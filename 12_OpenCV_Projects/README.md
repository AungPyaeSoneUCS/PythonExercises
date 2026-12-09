<div align="center">

# 🖼️ OpenCV Projects

![Projects](https://img.shields.io/badge/Projects-150-111827?style=for-the-badge)
![Levels](https://img.shields.io/badge/Levels-3-6366f1?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x%20%2B%20NumPy-5C3EE8?style=for-the-badge)

**150 runnable computer-vision projects — 50 Basic, 50 Normal and 50 Advanced.**
Every project runs **without downloading an image**: a generated test card or scene is used when no path is supplied.

[🌱 Basic](01_Basic/README.md) · [⚙️ Normal](02_Normal/README.md) · [🚀 Advanced](03_Advanced/README.md) · [🏠 Home](../README.md)

</div>

---

## 🚀 Why this collection

- **Self-contained** — every project is one numbered file and runs on its own.
- **Progressive** — start with pixels and colours, finish with document scanners, tracking and HDR.
- **No downloads** — sample images and scenes are generated with NumPy when you do not pass a photo.
- **Headless-friendly** — each project exposes `main(show=False)` and returns the processed image.
- **Consistent API** — the same `main(path=None, show=True)` signature across all 150 projects.

## 📦 Requirements

```powershell
python -m pip install opencv-python numpy
```

The projects were written and smoke-tested with Python 3.14, OpenCV 5.1 and NumPy 2.5.

## ▶️ Run a project

Change into a level folder so that `_helpers.py` can be imported, then run a file:

```powershell
cd 12_OpenCV_Projects\01_Basic
python 01_load_and_show.py
```

Pass your own image as the first argument:

```powershell
python 26_crop_region.py C:\photos\cat.jpg
```

Press any key in the OpenCV window to close it. Projects that save a result write it to
the level's `output/` folder, which is created automatically.

## 🧩 How every project is built

Each file exposes the same entry point:

```python
def main(path=None, show=True):
    ...
    return image          # a NumPy array (BGR or grayscale)
```

- `path` — optional image file; a generated sample is used when it is missing or unreadable.
- `show` — when `False` nothing opens a window, so projects can run headless.
- The return value is always the processed image.

`_helpers.py` in each level provides `sample_image`, `load_image`, `caption`,
`side_by_side`, `show` and `save_output`. Each level has its own copy, so the
three folders can be moved independently.

## 🗺️ Level map

| Level | Folder | Projects | Focus |
| --- | --- | ---: | --- |
| 🧱 [Basic](01_Basic/README.md) | `01_Basic` | 50 | Pixels, colours, drawing, geometry, thresholds, blur and edges |
| ⚙️ [Normal](02_Normal/README.md) | `02_Normal` | 50 | Histograms, morphology, contours, features, Hough, warps and motion |
| 🚀 [Advanced](03_Advanced/README.md) | `03_Advanced` | 50 | Documents, detection, tracking, calibration, HDR and complete mini-apps |

Each level README lists all 50 projects with a one-line explanation and links to
the previous and next level.

## 🧪 Testing

Because every project returns its result, a simple harness can import the file,
call `main(show=False)` and check for a NumPy array. All 150 projects pass this check.
Generated images and videos are written to `output/` inside each level folder.

## 📝 Notes

- Windows paths with backslashes work; quote paths that contain spaces.
- The camera-calibration and stereo projects use synthetic chessboards and stereo pairs, so no hardware is needed.
- Tracker projects (MIL, CamShift, MeanShift, Kalman) run on generated frame sequences.
- If a window does not appear, check that OpenCV was installed with GUI support.

---

<div align="center">

[🌱 Basic](01_Basic/README.md) · [⚙️ Normal](02_Normal/README.md) · [🚀 Advanced](03_Advanced/README.md) · [🏠 Home](../README.md)

</div>
