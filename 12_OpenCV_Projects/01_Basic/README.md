<div align="center">

# 🧱 Basic

![Level](https://img.shields.io/badge/Level-01-22c55e?style=for-the-badge)
![Projects](https://img.shields.io/badge/Projects-50-111827?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x%20%2B%20NumPy-5C3EE8?style=for-the-badge)

**Start with pixels and colour channels, then draw, transform, threshold, blur and detect edges.**

[Home](../../README.md) · [OpenCV catalogue](../README.md) · [Next: Normal](../02_Normal/README.md)

</div>

---

## 🎯 Focus

Pixels, colours, drawing, geometry, thresholds, blur and edges.

Every project is standalone, numbered and runs **without downloading any image**.
When no path is given, a generated test card (or another generated scene) is used.

## 📁 Projects

Run each file from this folder so that `_helpers.py` can be imported.

| # | File | What it demonstrates |
| ---: | --- | --- |
| 01 | `01_load_and_show.py` | Load an image and display it in a window. The console reports the pixel size and number of colour channels. |
| 02 | `02_save_image.py` | Read an image and write a copy into the output folder using cv2.imwrite. |
| 03 | `03_image_info.py` | Print width, height, channels, data type, memory size and pixel statistics, then draw the same facts on top of the picture. |
| 04 | `04_to_grayscale.py` | Remove the colour information with cv2.cvtColor and compare the two images side by side. |
| 05 | `05_split_channels.py` | Use cv2.split to separate the blue, green and red planes. Each plane is shown in its own colour for comparison. |
| 06 | `06_merge_channels.py` | Split the image, merge the planes again and prove the result is identical. Then merge them in a different order to swap colours. |
| 07 | `07_bgr_to_rgb.py` | OpenCV stores colours as BGR while most other libraries use RGB. Convert the order and see why displaying the RGB array looks wrong. |
| 08 | `08_color_invert.py` | Build a photographic negative with cv2.bitwise_not, which turns every value v into 255 - v. |
| 09 | `09_brightness.py` | Add a constant to every pixel with cv2.convertScaleAbs and compare a darker, normal and brighter version. |
| 10 | `10_contrast.py` | Multiply every pixel by a factor (alpha). Values above 1 stretch the contrast, values below 1 flatten it. |
| 11 | `11_blend_images.py` | cv2.addWeighted mixes two pictures with weights that add up to 1.0. Here the second picture is a mirror image of the first. |
| 12 | `12_add_images.py` | cv2.add saturates at 255 instead of wrapping around like NumPy uint8 addition. The second image is a brightened copy. |
| 13 | `13_subtract_images.py` | Subtracting a plain grey image darkens the picture while values never drop below zero (cv2.subtract clamps the result). |
| 14 | `14_bitwise_and.py` | Two overlapping white discs are combined with cv2.bitwise_and. Only the area where both masks are white survives. |
| 15 | `15_bitwise_or.py` | cv2.bitwise_or keeps a pixel if either mask is white, producing the union of two overlapping discs. |
| 16 | `16_bitwise_xor.py` | cv2.bitwise_xor keeps pixels that belong to exactly one mask, so the overlapping area disappears. |
| 17 | `17_bitwise_not.py` | cv2.bitwise_not flips black and white in a binary mask, which is a common way to select the background instead of the object. |
| 18 | `18_draw_line.py` | Draw two anti-aliased diagonal lines with cv2.line. The last two arguments are thickness and line type. |
| 19 | `19_draw_rectangle.py` | cv2.rectangle can draw an outline or a filled shape. This project shows both styles. |
| 20 | `20_draw_circle.py` | Concentric circles with different colours and thicknesses. A thickness of -1 fills the circle. |
| 21 | `21_draw_ellipse.py` | cv2.ellipse takes a centre, two axes, a rotation angle and a start and end angle in degrees. |
| 22 | `22_draw_polygon.py` | Build a hexagon from a NumPy array of points, fill it with fillPoly and outline it with polylines. |
| 23 | `23_draw_text.py` | cv2.putText writes text with Hershey fonts. This project shows several fonts, scales and colours. |
| 24 | `24_arrowed_line.py` | cv2.arrowedLine adds an arrow head to a line. The tipLength argument controls the size of the head. |
| 25 | `25_draw_markers.py` | cv2.drawMarker draws centred symbols that are useful for keypoints and calibration targets. |
| 26 | `26_crop_region.py` | NumPy slicing crops an image: image[y1:y2, x1:x2]. The chosen area is outlined on the original for comparison. |
| 27 | `27_resize_image.py` | Shrink to 25 %, shrink to 50 % and enlarge to 150 % with cv2.resize. Different interpolation methods are used for shrinking and growing. |
| 28 | `28_flip_image.py` | cv2.flip accepts 1 (horizontal), 0 (vertical) or -1 (both). All four versions are compared. |
| 29 | `29_rotate_90.py` | cv2.rotate turns an image by exact multiples of 90 degrees without any interpolation. |
| 30 | `30_rotate_by_angle.py` | Build a rotation matrix around the centre with cv2.getRotationMatrix2D and apply it with cv2.warpAffine. The canvas is enlarged to fit. |
| 31 | `31_translate_image.py` | A translation matrix moves every pixel by (tx, ty). Pixels pulled in from outside the image are filled with white. |
| 32 | `32_add_border.py` | cv2.copyMakeBorder can add constant, replicated, reflected or wrapped borders. All four styles are shown here. |
| 33 | `33_pixel_access.py` | Pixels are addressed as image[y, x] and return BGR values. The project reads a few points, marks them and writes a white square. |
| 34 | `34_modify_roi.py` | A region of interest (ROI) is a NumPy view. Copy it, paste it into another place and flip a second copy for a mirror effect. |
| 35 | `35_threshold_binary.py` | Every grey value above 127 becomes white and everything else becomes black. Thresholding turns a grey image into a mask. |
| 36 | `36_threshold_inverse.py` | THRESH_BINARY_INV swaps black and white compared with the normal binary threshold. |
| 37 | `37_threshold_truncate.py` | THRESH_TRUNC keeps values below the threshold and cuts everything above it down to the threshold. |
| 38 | `38_threshold_to_zero.py` | THRESH_TOZERO keeps bright pixels and turns everything below the threshold black; THRESH_TOZERO_INV does the opposite. |
| 39 | `39_adaptive_mean.py` | A single global threshold fails on uneven lighting. Adaptive thresholding compares each pixel with the mean of its neighbourhood. |
| 40 | `40_adaptive_gaussian.py` | Like the mean version but the local threshold is a weighted Gaussian average, which is smoother around edges. |
| 41 | `41_otsu_threshold.py` | Otsu's method searches all 256 thresholds and picks the one that best separates the two grey-value groups. A little blur helps it. |
| 42 | `42_mean_blur.py` | A mean filter replaces each pixel with the average of its 11 x 11 neighbourhood, softening noise and detail. |
| 43 | `43_gaussian_blur.py` | A Gaussian kernel gives nearby pixels more weight than distant ones. It is the usual first step before edge detection. |
| 44 | `44_median_blur.py` | The median filter is excellent at removing salt-and-pepper noise because a few extreme pixels cannot change the median. |
| 45 | `45_bilateral_filter.py` | A bilateral filter blurs similar nearby pixels but preserves strong edges, giving a smooth picture with sharp outlines. |
| 46 | `46_box_filter.py` | A box filter is an unweighted mean over a rectangle. Setting normalize=False sums the neighbourhood instead. |
| 47 | `47_sharpen_image.py` | cv2.filter2D applies a custom convolution kernel. This one boosts the centre pixel and subtracts its four neighbours. |
| 48 | `48_emboss_image.py` | An emboss kernel emphasises diagonal differences. Adding 128 keeps the result in the visible 0-255 range. |
| 49 | `49_sobel_edges.py` | Sobel calculates the horizontal and vertical gradients. Combining them gives an edge-strength image. |
| 50 | `50_hsv_color_mask.py` | Convert BGR to HSV, then use cv2.inRange to keep only the yellow sun. HSV separates colour (hue) from brightness, which is easier to threshold. |

## ▶️ Run a project

```powershell
cd 12_OpenCV_Projects\01_Basic
python 01_load_and_show.py
```

Pass your own image as the first argument:

```powershell
python 01_load_and_show.py C:\photos\your_photo.jpg
```

Press any key in the OpenCV window to close it.

## 📝 Notes

- `_helpers.py` provides `sample_image`, `load_image`, `caption`, `side_by_side`, `show` and `save_output`.
- Every file exposes `main(path=None, show=True)` and returns the processed image.
- Projects that save results write them to this level's `output/` folder.
- For a headless run, call `main(show=False)` from Python.

---

<div align="center">

[Home](../../README.md) · [OpenCV catalogue](../README.md) · [Next: Normal](../02_Normal/README.md)

</div>
