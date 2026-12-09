<div align="center">

# 🐍 Python Exercises

![Folders](https://img.shields.io/badge/Folders-14-111827?style=for-the-badge)
![Python files](https://img.shields.io/badge/Python%20files-1%2C204-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Level](https://img.shields.io/badge/Level-beginner%20to%20expert-6366f1?style=for-the-badge)
![Dependencies](https://img.shields.io/badge/Start-standard%20library-6b7280?style=for-the-badge)

**A progressive Python learning workspace — from first print statements to turtle art, computer vision, NLP and speech processing.**
Every folder has its own modern README with what you will learn, a grouped file index and run commands.

[🚀 Start here](#start-here) · [🗺️ Folder map](#folder-map) · [▶️ How to run](#how-to-run) · [📚 Folder guide](FOLDER_GUIDE.md)

</div>

---

<a id="start-here"></a>

## 🚀 Start here

| If you want to… | Go to |
| --- | --- |
| Learn Python from zero | [01 Hello & Variables](01_Hello_Variables/README.md) → [08 Mini Projects](08_Mini_Projects/README.md) |
| Draw with code | [07 Turtle Graphics](07_Turtle_Graphics/README.md) → [10 Turtle Gallery](10_Turtle/README.md) → [11 Asia Flags](11_Asia_Flags/README.md) |
| Process images and video | [12 OpenCV Projects](12_OpenCV_Projects/README.md) |
| Work with text | [13 NLP Projects](13_NLP_Projects/README.md) |
| Work with audio and speech | [14 Speech Processing](14_Speech_Processing_Projects/README.md) |
| See original broken files | [09 Projects Archive](09_Projects/README.md) |

<a id="folder-map"></a>

## 🗺️ Folder map

| # | Folder | Files | What it covers |
| ---: | --- | ---: | --- |
| 01 | [Hello, Variables & Numbers](01_Hello_Variables/README.md) | 45 | Hello world, variables, arithmetic, conversions |
| 02 | [Input, Strings & Types](02_Input_Types/README.md) | 45 | `input()`, strings, type conversion, formatting |
| 03 | [Conditions & Decisions](03_Conditions/README.md) | 45 | `if` / `elif` / `else`, comparisons, logic |
| 04 | [Loops & Iteration](04_Loops_Iteration/README.md) | 45 | `for`, `while`, ranges, patterns, sequences |
| 05 | [Functions & Reuse](05_Functions/README.md) | 45 | Reusable functions with arguments and return values |
| 06 | [Lists, Strings & Matrices](06_Lists_Strings_Matrices/README.md) | 45 | Lists, strings, dictionaries, matrices |
| 07 | [Turtle Graphics](07_Turtle_Graphics/README.md) | 45 | First turtle drawing exercises |
| 08 | [Mini Projects](08_Mini_Projects/README.md) | 150 | Console apps: games, calculators, trackers, file tools |
| 09 | [Projects Archive](09_Projects/README.md) | 14 | Original broken/empty practice files (kept for reference) |
| 10 | [Turtle Gallery](10_Turtle/README.md) | 176 | Themed turtle artworks, easy to hard |
| 11 | [Asia Flags](11_Asia_Flags/README.md) | 48 | No-input turtle flag drawings for Asian countries |
| 12 | [OpenCV Projects](12_OpenCV_Projects/README.md) | 150 | Image processing: 50 basic, 50 normal, 50 advanced |
| 13 | [NLP Projects](13_NLP_Projects/README.md) | 150 | Text processing: 50 basic, 50 normal, 50 advanced |
| 14 | [Speech Processing](14_Speech_Processing_Projects/README.md) | 200 | Audio and speech: basic, intermediate, advanced, expert |

**1,204 Python files** in total. Each folder README links back here and to the
previous and next folder, so you can read the collection like a book.

### `10_Turtle` themed groups (easy → hard)

Each theme has its own README listing every artwork.

| Subfolder | Files | First → last |
| --- | ---: | --- |
| [`01_Basic_Shapes`](10_Turtle/01_Basic_Shapes/README.md) | 29 | `01_triangle_outline.py` → `29_filled_house.py` |
| [`02_Symbols`](10_Turtle/02_Symbols/README.md) | 8 | `01_arrow.py` → `08_filled_star.py` |
| [`03_Flowers_Nature`](10_Turtle/03_Flowers_Nature/README.md) | 18 | `01_leaf.py` → `18_cyan_sun.py` |
| [`04_Animals`](10_Turtle/04_Animals/README.md) | 9 | `01_fish.py` → `09_spider.py` |
| [`05_Vehicles_Machines`](10_Turtle/05_Vehicles_Machines/README.md) | 15 | `01_house.py` → `15_robot.py` |
| [`06_Spirals_Rings`](10_Turtle/06_Spirals_Rings/README.md) | 18 | `01_line_spiral.py` → `18_star_spiral.py` |
| [`07_Patterns_Grids`](10_Turtle/07_Patterns_Grids/README.md) | 23 | `01_grid_2x2.py` → `23_spiral_cluster.py` |
| [`08_Art_Mandalas`](10_Turtle/08_Art_Mandalas/README.md) | 13 | `01_tessellation_1.py` → `13_fractal_tree.py` |
| [`09_Tools_Demos`](10_Turtle/09_Tools_Demos/README.md) | 11 | `01_coordinate_axes.py` → `11_decorative_star.py` |
| [`10_Letters_Basic`](10_Turtle/10_Letters_Basic/README.md) | 6 | `01_letter_a_easy.py` → `06_letter_f_easy.py` |
| [`Letters_A_Z`](10_Turtle/Letters_A_Z/README.md) | 26 | `01_A_easy.py` → `26_Z_hard.py` |

<a id="how-to-run"></a>

## ▶️ How to run

Install Python 3, then from this folder run any file directly:

```powershell
python "01_Hello_Variables\greet_user_by_name.py"
python "08_Mini_Projects\task_todo_list.py"
python "10_Turtle\04_Animals\05_cat_face.py"
python "11_Asia_Flags\flag_japan.py"
python "10_Turtle\Letters_A_Z\01_A_easy.py"
```

Projects that load helpers are run from their level folder:

```powershell
cd "12_OpenCV_Projects\01_Basic"; python 01_load_and_show.py
cd "13_NLP_Projects\01_Basic\01_tokenize_words"; python tokenize_words.py
cd "14_Speech_Processing_Projects\01_Basic\01_generate_sine_wave"; python generate_sine_wave.py
```

Exercise and project files in folders 01–08 ask questions with `input()`. Type an answer and press Enter.

## 📦 Requirements by folder

| Folder | Needs |
| --- | --- |
| 01–06, 08, 09 | Python standard library only |
| 07, 10, 11 | `turtle` (bundled with Python) |
| 12 | `python -m pip install opencv-python numpy` |
| 13 | Standard library; a few Advanced demos use `numpy` |
| 14 | `numpy` |

## 📝 Notes

- Files in `09_Projects` are the original empty, incomplete or syntax-broken files. They were kept, not repaired.
- `calculator_with_errors.py` in `08_Mini_Projects` also contains the original syntax error and is kept for study.
- `10_Turtle/09_Tools_Demos/10_colour_moves.py` uses RGB values; it sets `colormode(255)` automatically.
- The six root letter files now live in `10_Turtle/10_Letters_Basic/`; the full polished A-Z set lives in `10_Turtle/Letters_A_Z/` with numbered filenames from easy to difficult.
- All 269 turtle scripts across folders 07, 10 and 11 run through to `mainloop()` and stay open until you close the window.
- Near-duplicate exercises were kept with numeric suffixes so no original work was lost.
- `pomodoro_focus_timer.py` and `util_countdown.py` use real `time.sleep()` delays on purpose.
- `12_OpenCV_Projects` is split into `01_Basic`, `02_Normal` and `03_Advanced`, with 50 numbered, runnable projects in each level. Each level has its own `_helpers.py` and an `output/` folder for saved results.
- `13_NLP_Projects` follows the same three-level layout with 50 projects per level. Every project runs immediately with built-in sample text, prints a readable report, and links to the rest of the collection from its README.
- `14_Speech_Processing_Projects` adds a fourth level: `01_Basic`, `02_Intermediate`, `03_Advanced` and `04_Expert`, with 50 projects each. Every project generates synthetic audio, runs headlessly with `numpy`, and links to the rest of the collection from its README.

For the full original-to-new filename mapping, see [`FOLDER_GUIDE.md`](FOLDER_GUIDE.md).

---

<div align="center">

**Pick a folder, open its README, and run the first file. That is the whole method.**

[🚀 01 Hello & Variables](01_Hello_Variables/README.md) · [🎨 10 Turtle Gallery](10_Turtle/README.md) · [🖼️ 12 OpenCV](12_OpenCV_Projects/README.md) · [🧠 13 NLP](13_NLP_Projects/README.md) · [🎙️ 14 Speech](14_Speech_Processing_Projects/README.md)

</div>
