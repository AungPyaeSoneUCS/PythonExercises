<div align="center">

# 🚀 Advanced

![Level](https://img.shields.io/badge/Level-03-a855f7?style=for-the-badge)
![Projects](https://img.shields.io/badge/Projects-50-111827?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x%20%2B%20NumPy-5C3EE8?style=for-the-badge)

**Build complete mini-apps: document scanning, detection, tracking, calibration, HDR and measurement.**

[Home](../../README.md) · [OpenCV catalogue](../README.md) · [Prev: Normal](../02_Normal/README.md)

</div>

---

## 🎯 Focus

Documents, detection, tracking, calibration, HDR and complete mini-apps.

Every project is standalone, numbered and runs **without downloading any image**.
When no path is given, a generated test card (or another generated scene) is used.

## 📁 Projects

Run each file from this folder so that `_helpers.py` can be imported.

| # | File | What it demonstrates |
| ---: | --- | --- |
| 01 | `01_document_scanner.py` | Find the four corners of a photographed sheet, warp it flat with a perspective transform and return a clean top-down scan. |
| 02 | `02_omr_sheet.py` | Locate filled answer bubbles on a generated exam sheet, compare them with the answer key and print the score. |
| 03 | `03_license_plate.py` | Use brightness and aspect ratio to find a rectangular plate on a generated car, crop it and enlarge the characters. |
| 04 | `04_lane_detection.py` | Canny edges plus a trapezoid region of interest and Hough segments find the left and right lane boundaries of a synthetic road. |
| 05 | `05_traffic_signs.py` | Separate red and blue signs with HSV masks, then count polygon vertices to tell a circular sign from a triangular or square one. |
| 06 | `06_table_grid.py` | Morphological line extraction plus projection profiles find the horizontal and vertical rules of a table and count its cells. |
| 07 | `07_text_line_detect.py` | A wide morphological closing joins letters into words and lines. The resulting contours are the text-line boxes used by OCR pre-processing. |
| 08 | `08_privacy_blur.py` | Skin-coloured regions are found in YCrCb, filtered by size and then pixelated so faces cannot be recognised. |
| 09 | `09_deskew_text.py` | The minimum-area rectangle around all dark text pixels gives the skew angle. Rotating by the negative angle straightens the page. |
| 10 | `10_grabcut_object.py` | GrabCut labels pixels as foreground or background using colour models. A rectangle around the object is enough to start it. |
| 11 | `11_watershed_coins.py` | Distance-transform peaks seed a watershed flood, so coins that overlap are split into separate objects instead of one blob. |
| 12 | `12_kmeans_quantize.py` | cv2.kmeans groups the pixels of a photo into k colour clusters. Using fewer clusters gives a poster-like image with a tiny palette. |
| 13 | `13_knn_digits.py` | Render many small digit images, describe each one as a normalised 20 x 20 patch and classify new digits by nearest neighbour. |
| 14 | `14_centroid_colors.py` | Define a small palette, convert it to Lab and assign every pixel to the nearest centroid. Lab distance matches human colour perception better than BGR. |
| 15 | `15_svd_compress.py` | Singular value decomposition keeps only the strongest r singular values. Even a handful of values captures the broad structure of a picture. |
| 16 | `16_dft_filter.py` | The 2D Fourier transform turns an image into frequencies. Masking low or high frequencies and transforming back gives blur or edge maps. |
| 17 | `17_hdr_merge.py` | Three exposures of the same scene are fused with MergeMertens, which keeps detail from the dark and bright frames without manual blending. |
| 18 | `18_tonemap_hdr.py` | A synthetic radiance map has values far beyond 0-255. Drago tone mapping compresses the range so it can be displayed. |
| 19 | `19_seamless_clone.py` | cv2.seamlessClone mixes a source patch into a destination using Poisson blending, so the patch matches the surrounding colour and light. |
| 20 | `20_panorama_stitch.py` | Two overlapping views of a textured scene are matched and blended by cv2.Stitcher into a single wide panorama. |
| 21 | `21_ecc_alignment.py` | findTransformECC searches for the warp that maximises correlation between two images. The recovered matrix removes a camera shift. |
| 22 | `22_multiscale_template.py` | A template is resized across many scales and matched at each one. The best score reports both the location and the size of the object. |
| 23 | `23_orb_homography.py` | Match ORB descriptors between an object and a cluttered scene, then use RANSAC homography to draw the object's outline in the scene. |
| 24 | `24_ratio_test.py` | For every SIFT descriptor, compare the two best matches. A match is kept only when the best is clearly better than the second best. |
| 25 | `25_camera_calibration.py` | Project a 9 x 6 chessboard through a known lens at several poses, recover the camera matrix with calibrateCamera and undistort a view. |
| 26 | `26_stereo_depth.py` | A random-dot stereo pair is built with three known depth planes. StereoSGBM recovers a disparity map that matches those planes. |
| 27 | `27_farneback_arrows.py` | Farneback flow is computed for every pixel. The colour image shows direction and the arrows sample the motion field on a grid. |
| 28 | `28_lk_point_tracking.py` | Detect good corners once, then follow them through twelve frames with Lucas-Kanade flow. The trails show how each point moved. |
| 29 | `29_video_stabilization.py` | Phase correlation estimates the translation between consecutive frames. Accumulating and removing that motion smooths the camera shake. |
| 30 | `30_mil_tracker.py` | The MIL tracker learns an object model from one rectangle and updates it every frame, handling gradual appearance changes. |
| 31 | `31_camshift_tracking.py` | CamShift adapts the search window to the object's size using a colour histogram. The ellipse follows a ball bouncing across the frame. |
| 32 | `32_meanshift_tracking.py` | MeanShift climbs the backprojection peak to follow an object. Unlike CamShift its window keeps a fixed size. |
| 33 | `33_kalman_filter.py` | A constant-velocity Kalman filter fuses a noisy position measurement with its own prediction, producing a much smoother track. |
| 34 | `34_mog2_motion.py` | A Gaussian mixture model learns the static background and marks pixels that do not fit, revealing moving objects. |
| 35 | `35_knn_motion.py` | The KNN subtractor keeps a small sample of recent background values per pixel. It often reacts faster than MOG2 after a scene change. |
| 36 | `36_motion_heatmap.py` | Foreground masks are accumulated over time. Frequently moving areas become hot colours, which is useful for camera placement and retail analytics. |
| 37 | `37_multi_color_tracking.py` | Three HSV masks isolate red, green and blue balls. Each centroid is recorded to draw a separate trail for every object. |
| 38 | `38_centroid_tracker.py` | Each detection is matched to an existing track by nearest centroid. A simple distance gate keeps IDs stable and removes lost objects. |
| 39 | `39_document_cleanup.py` | Dividing the image by a heavily blurred version of itself estimates the illumination and flattens uneven shadows before thresholding. |
| 40 | `40_receipt_enhance.py` | CLAHE lifts local contrast, adaptive thresholding removes the grey background and a median filter clears speckle noise. |
| 41 | `41_barcode_width_decode.py` | Every digit is drawn as a black bar whose width encodes its value. Scanning one row and measuring the bar runs recovers the digits. |
| 42 | `42_hand_gesture.py` | The convex hull of a hand contour has deep valleys between extended fingers. Counting those defects gives the number of fingers shown. |
| 43 | `43_shelf_count.py` | Products are more colourful than the shelf, so an HSV saturation mask isolates them and contours count the stocked items. |
| 44 | `44_circle_measure.py` | HoughCircles finds each circular part and its radius. A pixel-to-mm scale turns the measurements into real-world diameters. |
| 45 | `45_coin_sorter.py` | Contour area and enclosing radius separate small, medium and large coins, which are then arranged into tidy output columns. |
| 46 | `46_parking_counter.py` | Each marked slot is analysed separately. Occupied slots contain a car with strong edges and colour variation; empty slots are nearly flat. |
| 47 | `47_people_counter.py` | Background subtraction finds moving people and centroid matching keeps them linked. A virtual line counts every left-to-right crossing. |
| 48 | `48_video_writer.py` | Frames are written to an MJPG AVI with cv2.VideoWriter, then reopened with VideoCapture to prove the file contains the expected frames. |
| 49 | `49_qr_roundtrip.py` | The QR encoder creates a code, the project warps it into a scene and QRCodeDetector finds its corners and reads the payload. |
| 50 | `50_shape_measure.py` | A red reference square of known size sets the pixel-to-millimetre scale. Other coloured parts are then measured in millimetres. |

## ▶️ Run a project

```powershell
cd 12_OpenCV_Projects\03_Advanced
python 01_document_scanner.py
```

Pass your own image as the first argument:

```powershell
python 01_document_scanner.py C:\photos\your_photo.jpg
```

Press any key in the OpenCV window to close it.

## 📝 Notes

- `_helpers.py` provides `sample_image`, `load_image`, `caption`, `side_by_side`, `show` and `save_output`.
- Every file exposes `main(path=None, show=True)` and returns the processed image.
- Projects that save results write them to this level's `output/` folder.
- For a headless run, call `main(show=False)` from Python.

---

<div align="center">

[Home](../../README.md) · [OpenCV catalogue](../README.md) · [Prev: Normal](../02_Normal/README.md)

</div>
