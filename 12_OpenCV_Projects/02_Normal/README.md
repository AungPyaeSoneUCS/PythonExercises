<div align="center">

# ⚙️ Normal

![Level](https://img.shields.io/badge/Level-02-3b82f6?style=for-the-badge)
![Projects](https://img.shields.io/badge/Projects-50-111827?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x%20%2B%20NumPy-5C3EE8?style=for-the-badge)

**Move on to histograms, morphology, contours, feature detectors, Hough transforms, warps and motion.**

[Home](../../README.md) · [OpenCV catalogue](../README.md) · [Prev: Basic](../01_Basic/README.md) · [Next: Advanced](../03_Advanced/README.md)

</div>

---

## 🎯 Focus

Histograms, morphology, contours, features, Hough, warps and motion.

Every project is standalone, numbered and runs **without downloading any image**.
When no path is given, a generated test card (or another generated scene) is used.

## 📁 Projects

Run each file from this folder so that `_helpers.py` can be imported.

| # | File | What it demonstrates |
| ---: | --- | --- |
| 01 | `01_histogram.py` | cv2.calcHist counts how many pixels have each brightness. The 256 bins are drawn as a bar chart next to the image. |
| 02 | `02_histogram_equalize.py` | cv2.equalizeHist spreads the brightness values across the full range, which often improves contrast in dark or washed-out photographs. |
| 03 | `03_histogram_equalize_color.py` | Equalising the R, G and B channels separately distorts colours. The usual approach is to equalise only the Y (luminance) plane of YCrCb. |
| 04 | `04_clahe_contrast.py` | CLAHE (contrast limited adaptive histogram equalisation) boosts local detail without blowing out the whole image. It is applied to LAB's L channel. |
| 05 | `05_histogram_compare.py` | cv2.compareHist scores how similar two histograms are. Correlation near 1 means similar; chi-square and Bhattacharyya near 0 also mean similar. |
| 06 | `06_histogram_backprojection.py` | Build a colour histogram from the sun region, then ask every pixel how well it matches that histogram. The result is a probability mask. |
| 07 | `07_erode_image.py` | Erosion shrinks white regions by one kernel neighbourhood. It removes small specks and separates objects that just touch. |
| 08 | `08_dilate_image.py` | Dilation grows white regions and joins nearby parts. Thin lines and small gaps become thick and connected. |
| 09 | `09_morph_open.py` | Opening is erosion followed by dilation. It deletes small bright specks while leaving large objects almost unchanged. |
| 10 | `10_morph_close.py` | Closing is dilation followed by erosion. It fills small black holes and gaps without making the objects permanently larger. |
| 11 | `11_morph_gradient.py` | The gradient is dilation minus erosion, leaving a thick outline around every white object. |
| 12 | `12_top_hat.py` | Top-hat keeps bright details smaller than the kernel. Thin white text and highlights stand out while large bright areas disappear. |
| 13 | `13_black_hat.py` | Black-hat is closing minus the original image. It highlights dark details that are smaller than the structuring element. |
| 14 | `14_morph_kernels.py` | The kernel shape changes the result. A horizontal rectangle keeps horizontal lines, an ellipse rounds corners, and a cross is directional. |
| 15 | `15_find_contours.py` | cv2.findContours traces the boundary of every white region. Each contour is a NumPy array of (x, y) points ready for measuring. |
| 16 | `16_contour_measurements.py` | contourArea and arcLength give the size and outline length of each shape. Both numbers are useful for filtering and classifying objects. |
| 17 | `17_contour_boxes.py` | cv2.boundingRect returns the smallest upright rectangle around a contour. Boxes are handy for cropping and for simple object detectors. |
| 18 | `18_contour_rotated_rect.py` | cv2.minAreaRect finds the tightest rotated rectangle around a shape. boxPoints converts it to four corner points that can be drawn. |
| 19 | `19_contour_approx_polygon.py` | cv2.approxPolyDP simplifies a contour. The number of remaining vertices is a simple way to recognise triangles and rectangles. |
| 20 | `20_convex_hull.py` | The convex hull is the smallest convex shape that contains a contour. It is used to repair gaps and to find fingertips in hand tracking. |
| 21 | `21_contour_centers.py` | Image moments turn a binary shape into its area and centre of mass, which is more stable than the centre of a bounding box. |
| 22 | `22_count_shapes.py` | Classify every contour as a triangle, square or circle using the number of polygon vertices and the circularity score. |
| 23 | `23_connected_components.py` | cv2.connectedComponentsWithStats labels every separate white region and returns its area, bounding box and centre in one call. |
| 24 | `24_distance_transform.py` | cv2.distanceTransform records how far each white pixel is from the nearest black pixel. Bright peaks are the centres of thick objects. |
| 25 | `25_watershed_segment.py` | The watershed algorithm floods a colour image from marker seeds. Distance-transform peaks separate objects that are touching. |
| 26 | `26_canny_edges.py` | Canny uses two thresholds: strong edges survive, weak edges survive only when connected to a strong one. Three settings are compared. |
| 27 | `27_sobel_gradients.py` | Sobel gives the horizontal and vertical derivative of brightness. The magnitude shows all edges; the angle shows their direction. |
| 28 | `28_laplacian_edges.py` | The Laplacian is the second derivative of brightness. It reacts to rapid changes in every direction, so it highlights fine detail. |
| 29 | `29_scharr_edges.py` | The 3 x 3 Scharr kernel has better rotational symmetry than Sobel. The two gradient magnitudes are shown together. |
| 30 | `30_harris_corners.py` | The Harris response measures how strongly a neighbourhood changes in both directions. High responses are corners, not straight edges. |
| 31 | `31_shi_tomasi_corners.py` | goodFeaturesToTrack is the corner detector used by many trackers. It returns the strongest, well-separated corner points. |
| 32 | `32_sift_keypoints.py` | SIFT finds scale-invariant keypoints and describes each one with a 128-number vector. Circles show position, scale and orientation. |
| 33 | `33_orb_keypoints.py` | ORB is a fast, patent-free alternative to SIFT. It combines FAST corner detection with a binary descriptor. |
| 34 | `34_orb_matching.py` | Detect ORB features in a picture and in a rotated, scaled copy, then match the descriptors with a brute-force Hamming matcher. |
| 35 | `35_hough_lines.py` | HoughLines turns edge points into (rho, theta) lines. Every edge pixel votes for all lines that could pass through it. |
| 36 | `36_probabilistic_hough.py` | HoughLinesP returns line segments with two endpoints instead of an infinite line, which is much easier to draw on a road scene. |
| 37 | `37_hough_circles.py` | HoughCircles finds circular edges without needing a clean binary mask. It returns centre, radius and a confidence for each circle. |
| 38 | `38_template_match.py` | cv2.matchTemplate slides a small template over a larger image and scores every position. The best score marks the object. |
| 39 | `39_template_match_all.py` | Repeated objects produce several peaks in the correlation map. After each match the peak is erased and the search continues. |
| 40 | `40_perspective_warp.py` | getPerspectiveTransform maps four points to four new points. The inverse matrix restores the original view without the distortion. |
| 41 | `41_affine_transform.py` | getAffineTransform needs only three point pairs. It preserves parallel lines, which is enough for rotation, scaling and shearing. |
| 42 | `42_remap_ripple.py` | cv2.remap reads every output pixel from a coordinate stored in a map. Sine waves in the maps create a glass-like ripple. |
| 43 | `43_inpaint_damage.py` | cv2.inpaint rebuilds damaged pixels from their surroundings. The mask marks only the scratches, not the whole picture. |
| 44 | `44_denoise_photo.py` | Gaussian noise is added on purpose, then removed with fastNlMeans. PSNR measures how close the result is to the clean original. |
| 45 | `45_background_median.py` | When a small object moves across a fixed camera view, the per-pixel median of many frames produces an empty background plate. |
| 46 | `46_frame_difference.py` | Subtract two consecutive frames to reveal moving objects. Static background cancels out; anything that moved leaves a bright blob. |
| 47 | `47_lucas_kanade_flow.py` | Sparse optical flow follows a few good corners from one frame to the next. Arrows show how each point moved. |
| 48 | `48_dense_flow.py` | Farneback computes a motion vector for every pixel. Hue shows the direction and brightness shows the speed of the movement. |
| 49 | `49_face_skin_detect.py` | Skin has a narrow range in the YCrCb colour space. The largest skin blob gives a useful face region without a trained face model. |
| 50 | `50_color_tracking.py` | Threshold the red ball in HSV, find its centre with image moments and draw the path it took across the frames. |

## ▶️ Run a project

```powershell
cd 12_OpenCV_Projects\02_Normal
python 01_histogram.py
```

Pass your own image as the first argument:

```powershell
python 01_histogram.py C:\photos\your_photo.jpg
```

Press any key in the OpenCV window to close it.

## 📝 Notes

- `_helpers.py` provides `sample_image`, `load_image`, `caption`, `side_by_side`, `show` and `save_output`.
- Every file exposes `main(path=None, show=True)` and returns the processed image.
- Projects that save results write them to this level's `output/` folder.
- For a headless run, call `main(show=False)` from Python.

---

<div align="center">

[Home](../../README.md) · [OpenCV catalogue](../README.md) · [Prev: Basic](../01_Basic/README.md) · [Next: Advanced](../03_Advanced/README.md)

</div>
