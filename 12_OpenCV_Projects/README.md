# OpenCV Projects - 150 Runnable Examples

A progressive OpenCV workbook in three levels:

| Level | Folder | Projects | Focus |
| --- | --- | ---: | --- |
| Basic | `01_Basic` | 50 | Pixels, colours, drawing, geometry, thresholds, blur and edges |
| Normal | `02_Normal` | 50 | Histograms, morphology, contours, features, Hough, warps and motion |
| Advanced | `03_Advanced` | 50 | Documents, detection, tracking, calibration, HDR and complete mini-apps |

Every project is standalone, numbered, and runs **without downloading any image**.
When no path is given, a generated test card (or another generated scene) is used.

## Requirements

```powershell
python -m pip install opencv-python numpy
```

The projects were written and smoke-tested with Python 3.14, OpenCV 5.1 and NumPy 2.5.

## Run a project

Change into a level folder so that `_helpers.py` can be imported, then run a file:

```powershell
cd 12_OpenCV_Projects\01_Basic
python 01_load_and_show.py
```

You can also pass your own image:

```powershell
python 26_crop_region.py C:\photos\cat.jpg
```

Press any key in the OpenCV window to close it. Files that save a result write it to
the level's `output/` folder (created automatically).

## How each file is organised

Every project exposes the same function, which makes the whole set easy to test:

```python
def main(path=None, show=True):
    ...
    return image          # a NumPy array (BGR or grayscale)
```

- `path` - optional image file; a generated sample is used when it is missing or unreadable.
- `show` - when `False` nothing opens a window, so the projects can run headless.
- The return value is always the processed image.

`_helpers.py` in each level provides `sample_image`, `load_image`, `caption`,
`side_by_side`, `show`, and `save_output`. Each level has its own copy, so the three
folders can be moved independently.

## Basic - 01_Basic (50 projects)

| # | File | What it demonstrates |
| ---: | --- | --- |
| 01 | `01_load_and_show.py` | Load an image and display it |
| 02 | `02_save_image.py` | Write an image to disk |
| 03 | `03_image_info.py` | Read shape, dtype and channel information |
| 04 | `04_to_grayscale.py` | Convert BGR to grayscale |
| 05 | `05_split_channels.py` | Split the blue, green and red channels |
| 06 | `06_merge_channels.py` | Merge channels back into a colour image |
| 07 | `07_bgr_to_rgb.py` | Convert BGR to RGB for other libraries |
| 08 | `08_color_invert.py` | Invert every colour value |
| 09 | `09_brightness.py` | Add a constant to change brightness |
| 10 | `10_contrast.py` | Scale values to change contrast |
| 11 | `11_blend_images.py` | Blend two images with `addWeighted` |
| 12 | `12_add_images.py` | Safe saturation arithmetic with `add` |
| 13 | `13_subtract_images.py` | Subtract a constant image |
| 14 | `14_bitwise_and.py` | Keep the overlap of two masks |
| 15 | `15_bitwise_or.py` | Combine two masks |
| 16 | `16_bitwise_xor.py` | Keep pixels in exactly one mask |
| 17 | `17_bitwise_not.py` | Invert a binary mask |
| 18 | `18_draw_line.py` | Draw straight lines |
| 19 | `19_draw_rectangle.py` | Draw outlined and filled rectangles |
| 20 | `20_draw_circle.py` | Draw circles |
| 21 | `21_draw_ellipse.py` | Draw rotated ellipses |
| 22 | `22_draw_polygon.py` | Fill and outline a polygon |
| 23 | `23_draw_text.py` | Draw text with different fonts and scales |
| 24 | `24_arrowed_line.py` | Draw arrows |
| 25 | `25_draw_markers.py` | Draw cross, star and diamond markers |
| 26 | `26_crop_region.py` | Crop with NumPy slicing |
| 27 | `27_resize_image.py` | Resize with several interpolation modes |
| 28 | `28_flip_image.py` | Flip horizontally, vertically and both ways |
| 29 | `29_rotate_90.py` | Rotate in 90 degree steps |
| 30 | `30_rotate_by_angle.py` | Rotate by any angle around a centre |
| 31 | `31_translate_image.py` | Shift an image with an affine matrix |
| 32 | `32_add_border.py` | Add constant, reflect and replicate borders |
| 33 | `33_pixel_access.py` | Read and write individual pixels |
| 34 | `34_modify_roi.py` | Copy and paste a region of interest |
| 35 | `35_threshold_binary.py` | Basic binary threshold |
| 36 | `36_threshold_inverse.py` | Inverse binary threshold |
| 37 | `37_threshold_truncate.py` | Truncate values above a limit |
| 38 | `38_threshold_to_zero.py` | Keep bright pixels and zero the rest |
| 39 | `39_adaptive_mean.py` | Adaptive mean threshold |
| 40 | `40_adaptive_gaussian.py` | Adaptive Gaussian threshold |
| 41 | `41_otsu_threshold.py` | Otsu automatic threshold selection |
| 42 | `42_mean_blur.py` | Mean (box) blur |
| 43 | `43_gaussian_blur.py` | Gaussian blur |
| 44 | `44_median_blur.py` | Median blur for salt-and-pepper noise |
| 45 | `45_bilateral_filter.py` | Edge-preserving bilateral filter |
| 46 | `46_box_filter.py` | Normalised versus unnormalised box filter |
| 47 | `47_sharpen_image.py` | Sharpen with a convolution kernel |
| 48 | `48_emboss_image.py` | Emboss with a convolution kernel |
| 49 | `49_sobel_edges.py` | Sobel horizontal and vertical edges |
| 50 | `50_hsv_color_mask.py` | Isolate a colour with an HSV mask |

## Normal - 02_Normal (50 projects)

| # | File | What it demonstrates |
| ---: | --- | --- |
| 01 | `01_histogram.py` | Plot a grayscale histogram |
| 02 | `02_histogram_equalize.py` | Global histogram equalisation |
| 03 | `03_histogram_equalize_color.py` | Equalise the value channel of a colour image |
| 04 | `04_clahe_contrast.py` | CLAHE local contrast enhancement |
| 05 | `05_histogram_compare.py` | Compare histograms with four metrics |
| 06 | `06_histogram_backprojection.py` | Locate colours with backprojection |
| 07 | `07_erode_image.py` | Erosion shrinks bright regions |
| 08 | `08_dilate_image.py` | Dilation grows bright regions |
| 09 | `09_morph_open.py` | Opening removes small noise |
| 10 | `10_morph_close.py` | Closing fills small holes |
| 11 | `11_morph_gradient.py` | Morphological gradient outlines edges |
| 12 | `12_top_hat.py` | Top-hat extracts small bright details |
| 13 | `13_black_hat.py` | Black-hat extracts small dark details |
| 14 | `14_morph_kernels.py` | Compare rectangle, ellipse and cross kernels |
| 15 | `15_find_contours.py` | Find and outline contours |
| 16 | `16_contour_measurements.py` | Area, perimeter and circularity |
| 17 | `17_contour_boxes.py` | Axis-aligned bounding boxes |
| 18 | `18_contour_rotated_rect.py` | Rotated rectangles and orientation |
| 19 | `19_contour_approx_polygon.py` | Approximate a contour with fewer points |
| 20 | `20_convex_hull.py` | Draw the convex hull |
| 21 | `21_contour_centers.py` | Compute centroids with moments |
| 22 | `22_count_shapes.py` | Sort shapes by vertex count |
| 23 | `23_connected_components.py` | Label connected regions |
| 24 | `24_distance_transform.py` | Distance to the nearest background pixel |
| 25 | `25_watershed_segment.py` | Separate touching objects with watershed |
| 26 | `26_canny_edges.py` | Canny edge detection |
| 27 | `27_sobel_gradients.py` | Sobel gradient magnitude and direction |
| 28 | `28_laplacian_edges.py` | Laplacian edge response |
| 29 | `29_scharr_edges.py` | Scharr versus Sobel kernels |
| 30 | `30_harris_corners.py` | Harris corner response |
| 31 | `31_shi_tomasi_corners.py` | Shi-Tomasi good features to track |
| 32 | `32_sift_keypoints.py` | SIFT keypoints and descriptors |
| 33 | `33_orb_keypoints.py` | ORB keypoints and descriptors |
| 34 | `34_orb_matching.py` | Match ORB features between images |
| 35 | `35_hough_lines.py` | Standard Hough line transform |
| 36 | `36_probabilistic_hough.py` | Probabilistic Hough line segments |
| 37 | `37_hough_circles.py` | Hough circle detection |
| 38 | `38_template_match.py` | Find one template match |
| 39 | `39_template_match_all.py` | Find every template match above a threshold |
| 40 | `40_perspective_warp.py` | Perspective transform from four points |
| 41 | `41_affine_transform.py` | Affine transform from three points |
| 42 | `42_remap_ripple.py` | Ripple distortion with `remap` |
| 43 | `43_inpaint_damage.py` | Remove scratches with inpainting |
| 44 | `44_denoise_photo.py` | Non-local means denoising |
| 45 | `45_background_median.py` | Build a background from a median stack |
| 46 | `46_frame_difference.py` | Detect motion with frame differencing |
| 47 | `47_lucas_kanade_flow.py` | Sparse Lucas-Kanade optical flow |
| 48 | `48_dense_flow.py` | Dense Farneback optical flow |
| 49 | `49_face_skin_detect.py` | Find face-like regions with a skin mask |
| 50 | `50_color_tracking.py` | Follow a coloured ball through frames |

## Advanced - 03_Advanced (50 projects)

| # | File | What it demonstrates |
| ---: | --- | --- |
| 01 | `01_document_scanner.py` | Find a sheet's corners and warp a flat scan |
| 02 | `02_omr_sheet.py` | Read a multiple-choice OMR answer sheet |
| 03 | `03_license_plate.py` | Locate a licence plate with edges and contours |
| 04 | `04_lane_detection.py` | Detect road lanes with a trapezoid mask |
| 05 | `05_traffic_signs.py` | Classify signs by polygon shape |
| 06 | `06_table_grid.py` | Detect table rows and columns |
| 07 | `07_text_line_detect.py` | Group text into lines with morphology |
| 08 | `08_privacy_blur.py` | Blur detected faces for privacy |
| 09 | `09_deskew_text.py` | Estimate skew and straighten a document |
| 10 | `10_grabcut_object.py` | Cut an object out with GrabCut |
| 11 | `11_watershed_coins.py` | Separate touching coins with watershed |
| 12 | `12_kmeans_quantize.py` | Reduce colours with k-means |
| 13 | `13_knn_digits.py` | Nearest-neighbour digit classifier |
| 14 | `14_centroid_colors.py` | Classify colours by nearest centroid |
| 15 | `15_svd_compress.py` | Compress an image with SVD |
| 16 | `16_dft_filter.py` | Low-pass and high-pass filtering in frequency space |
| 17 | `17_hdr_merge.py` | Merge bracketed exposures with Mertens |
| 18 | `18_tonemap_hdr.py` | Tonemap an HDR radiance map |
| 19 | `19_seamless_clone.py` | Clone a patch seamlessly |
| 20 | `20_panorama_stitch.py` | Stitch overlapping views into a panorama |
| 21 | `21_ecc_alignment.py` | Align frames with the ECC algorithm |
| 22 | `22_multiscale_template.py` | Match a template across many scales |
| 23 | `23_orb_homography.py` | Locate an object with ORB and RANSAC |
| 24 | `24_ratio_test.py` | Filter matches with Lowe's ratio test |
| 25 | `25_camera_calibration.py` | Recover a camera matrix from chessboards |
| 26 | `26_stereo_depth.py` | Recover disparity from a stereo pair |
| 27 | `27_farneback_arrows.py` | Visualise dense flow with colour and arrows |
| 28 | `28_lk_point_tracking.py` | Track corners through a sequence |
| 29 | `29_video_stabilization.py` | Remove camera shake with phase correlation |
| 30 | `30_mil_tracker.py` | Track an object with the MIL tracker |
| 31 | `31_camshift_tracking.py` | Follow a ball with CamShift |
| 32 | `32_meanshift_tracking.py` | Follow an object with Mean Shift |
| 33 | `33_kalman_filter.py` | Smooth noisy measurements with a Kalman filter |
| 34 | `34_mog2_motion.py` | Detect motion with MOG2 background subtraction |
| 35 | `35_knn_motion.py` | Detect motion with KNN background subtraction |
| 36 | `36_motion_heatmap.py` | Accumulate a motion heatmap |
| 37 | `37_multi_color_tracking.py` | Track red, green and blue objects together |
| 38 | `38_centroid_tracker.py` | Assign stable IDs with a centroid tracker |
| 39 | `39_document_cleanup.py` | Remove uneven shadows from a document |
| 40 | `40_receipt_enhance.py` | Enhance a receipt photo with CLAHE |
| 41 | `41_barcode_width_decode.py` | Decode a width-modulated barcode |
| 42 | `42_hand_gesture.py` | Count fingers with convexity defects |
| 43 | `43_shelf_count.py` | Count products on a shelf |
| 44 | `44_circle_measure.py` | Measure circle diameters in millimetres |
| 45 | `45_coin_sorter.py` | Classify and sort coins by size |
| 46 | `46_parking_counter.py` | Count occupied parking spaces |
| 47 | `47_people_counter.py` | Count people crossing a virtual line |
| 48 | `48_video_writer.py` | Write frames to a video and read them back |
| 49 | `49_qr_roundtrip.py` | Generate a QR code and decode it from a scene |
| 50 | `50_shape_measure.py` | Measure parts using a reference square |

## Testing

Each project returns its result, so a simple harness can import the file, call
`main(show=False)` and check for a NumPy array. All 150 projects pass this check.
Generated images and videos are written to `output/` inside each level folder.
