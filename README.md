# Python Exercises - Learning Workspace

A progressive collection of Python practice files, turtle graphics, and console projects.

## Folder map

| Folder | Files | What it covers |
| --- | ---: | --- |
| `01_Hello_Variables` | 45 | Hello world, variables, arithmetic, conversions |
| `02_Input_Types` | 45 | `input()`, strings, type conversion, formatting |
| `03_Conditions` | 45 | `if` / `elif` / `else`, comparisons, logic |
| `04_Loops_Iteration` | 45 | `for`, `while`, ranges, patterns, sequences |
| `05_Functions` | 45 | Reusable functions with arguments and return values |
| `06_Lists_Strings_Matrices` | 45 | Lists, strings, dictionaries, matrices |
| `07_Turtle_Graphics` | 45 | First turtle drawing exercises |
| `08_Mini_Projects` | 150 | Console projects: games, calculators, trackers, file tools |
| `09_Projects` | 14 | Archive of original broken/empty practice files (kept for reference) |
| `10_Turtle` | 150 | Renamed turtle gallery in 10 themed easy-to-hard subfolders |
| `11_Asia_Flags` | 48 | Beautiful no-input turtle flag drawings for Asian countries |
| `12_OpenCV_Projects` | 150 | OpenCV image processing: 50 basic, 50 normal, 50 advanced projects |
| `13_NLP_Projects` | 150 | NLP text processing: 50 basic, 50 normal, 50 advanced projects |
| `14_Speech_Processing_Projects` | 200 | Speech processing: 50 basic, 50 intermediate, 50 advanced, 50 expert projects |
| `10_Turtle/Letters_A_Z` | 26 | Corrected A-Z turtle letters, ordered easy to difficult |

Total: **1566 Python/text files** across the folders, plus this README, `FOLDER_GUIDE.md`, and the OpenCV, NLP and speech project guides.

### `10_Turtle` themed groups (easy → hard)

| Subfolder | Files | First → last |
| --- | ---: | --- |
| `10_Turtle/01_Basic_Shapes` | 29 | `01_triangle_outline.py` → `29_filled_house.py` |
| `10_Turtle/02_Symbols` | 8 | `01_arrow.py` → `08_filled_star.py` |
| `10_Turtle/03_Flowers_Nature` | 18 | `01_leaf.py` → `18_cyan_sun.py` |
| `10_Turtle/04_Animals` | 9 | `01_fish.py` → `09_spider.py` |
| `10_Turtle/05_Vehicles_Machines` | 15 | `01_house.py` → `15_robot.py` |
| `10_Turtle/06_Spirals_Rings` | 18 | `01_line_spiral.py` → `18_star_spiral.py` |
| `10_Turtle/07_Patterns_Grids` | 23 | `01_grid_2x2.py` → `23_spiral_cluster.py` |
| `10_Turtle/08_Art_Mandalas` | 13 | `01_tessellation_1.py` → `13_fractal_tree.py` |
| `10_Turtle/09_Tools_Demos` | 11 | `01_coordinate_axes.py` → `11_decorative_star.py` |
| `10_Turtle/10_Letters_Basic` | 6 | `01_letter_a_easy.py` → `06_letter_f_easy.py` |
| `10_Turtle/Letters_A_Z` | 26 | `01_A_easy.py` → `26_Z_hard.py` |

## How to run

Install Python 3, then from this folder run:

```powershell
python "01_Hello_Variables\greet_user_by_name.py"
python "08_Mini_Projects\task_todo_list.py"
python "10_Turtle\04_Animals\05_cat_face.py"
python "11_Asia_Flags\flag_japan.py"
python "10_Turtle\Letters_A_Z\01_A_easy.py"
cd "12_OpenCV_Projects\01_Basic"; python 01_load_and_show.py
cd "13_NLP_Projects\01_Basic\01_tokenize_words"; python tokenize_words.py
cd "14_Speech_Processing_Projects\01_Basic\01_generate_sine_wave"; python generate_sine_wave.py
```

Exercise and project files in folders 01-08 ask questions with `input()`. Type an answer and press Enter.

The 150 OpenCV files need `opencv-python` and `numpy` (`python -m pip install opencv-python numpy`). Run them from inside their level folder so `_helpers.py` can be imported. Every OpenCV project generates its own sample image, so no downloads are required; pass an image path as the first argument to use your own photo. See `12_OpenCV_Projects/README.md` for the full project list.

The 150 NLP projects are self-contained single files and use only the Python standard library, except a few Advanced embedding and attention demos that also use `numpy`. There are no datasets to download and no API keys. Each project folder contains its own README with sample output and previous/next navigation. Start at `13_NLP_Projects/README.md` for the full catalogue.

The 200 speech-processing projects are self-contained single files that use `numpy` plus the Python standard library. Every project synthesizes its own audio, so no microphone, WAV download or API key is required. Each project folder has its own README with real captured output and previous/next navigation. Start at `14_Speech_Processing_Projects/README.md` for the full catalogue.

All turtle files in folders 07, 10, and 11 are polished standalone artworks with **no input required**. They use fixed attractive colours and sizes, a soft background, a window title, and a clean finish. Every window stays open until you close it. `10_Turtle` is split into the themed groups below; inside each group, `01` is the easiest and the highest number is the hardest.

`pomodoro_focus_timer.py` and `util_countdown.py` use real `time.sleep()` delays on purpose.

## Notes

- Files in `09_Projects` are the original empty, incomplete, or syntax-broken files. They were kept, not repaired.
- `calculator_with_errors.py` in `08_Mini_Projects` also contains the original syntax error and is kept for study.
- `10_Turtle/09_Tools_Demos/10_colour_moves.py` uses RGB values; it sets `colormode(255)` automatically.
- The six root letter files now live in `10_Turtle/10_Letters_Basic/`; the full polished A-Z set lives in `10_Turtle/Letters_A_Z/` with numbered filenames from easy to difficult.
- The A-Z letters were fixed so their sparkle colours are valid; all 269 turtle scripts now run through to `mainloop()` and stay open.
- Near-duplicate exercises were kept with numeric suffixes so no original work was lost.
- `12_OpenCV_Projects` is split into `01_Basic`, `02_Normal`, and `03_Advanced`, with 50 numbered, runnable projects in each level. Each level has its own `_helpers.py` and an `output/` folder for saved results.
- `13_NLP_Projects` follows the same three-level layout with 50 projects per level. Every project runs immediately with built-in sample text, prints a readable report, and links to the rest of the collection from its README.
- `14_Speech_Processing_Projects` adds a fourth level: `01_Basic`, `02_Intermediate`, `03_Advanced` and `04_Expert`, with 50 projects each. Every project generates synthetic audio, runs headlessly with `numpy`, and links to the rest of the collection from its README.

For the full original-to-new filename mapping, see `FOLDER_GUIDE.md`.
