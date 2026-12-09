# Python Exercises - Folder Guide

Files were renamed by what the code does and grouped into numbered folders.
Use the number prefix to tell groups apart at a glance.

1. **[01_Hello_Variables](01_Hello_Variables/README.md)** - hello world, variables, simple arithmetic, conversions
2. **[02_Input_Types](02_Input_Types/README.md)** - user input, strings, type conversion, shape calculations
3. **[03_Conditions](03_Conditions/README.md)** - if / elif / else, comparisons, logical operators
4. **[04_Loops_Iteration](04_Loops_Iteration/README.md)** - for / while loops, ranges, tables, counting, sequences
5. **[05_Functions](05_Functions/README.md)** - void and return functions, reusable calculations
6. **[06_Lists_Strings_Matrices](06_Lists_Strings_Matrices/README.md)** - lists, string indexing/slicing, matrices, vowel counts
7. **[07_Turtle_Graphics](07_Turtle_Graphics/README.md)** - turtle drawings and patterns
8. **[08_Mini_Projects](08_Mini_Projects/README.md)** - 150 console projects: banking, calculators, file handling, games
9. **[09_Projects](09_Projects/README.md)** - archive of empty, incomplete, syntax-broken originals and IDE boilerplate
10. **[10_Turtle](10_Turtle/README.md)** - 176 polished artworks in 10 themed groups plus the full A-Z alphabet
11. **[11_Asia_Flags](11_Asia_Flags/README.md)** - no-input, polished turtle flag drawings for 48 Asian countries
12. **[12_OpenCV_Projects](12_OpenCV_Projects/README.md)** - 150 numbered OpenCV projects in three levels: 50 basic, 50 normal, 50 advanced
13. **[13_NLP_Projects](13_NLP_Projects/README.md)** - 150 numbered NLP projects in three levels: 50 basic, 50 normal, 50 advanced
14. **[14_Speech_Processing_Projects](14_Speech_Processing_Projects/README.md)** - 200 numbered speech-processing projects in four levels: 50 basic, 50 intermediate, 50 advanced, 50 expert

Every folder above has its own modern README with learning goals, a grouped file
index and run commands. Each README links back to the root catalogue and to the
previous and next folder.

Notes:
- All turtle files in folders 07, 10 and 11 are polished to run without any `input()` prompts, and every window stays open until you close it.
- The 176 files in `10_Turtle` are grouped into 10 themed subfolders plus `Letters_A_Z`, numbered `01` (easiest) upward within each theme. Each group has its own README.
- `10_Turtle/Letters_A_Z` holds 26 corrected, polished letters named `01_A_easy.py` through `26_Z_hard.py`; a short `10_Letters_Basic` group holds the six former root letter files.
- Near-identical exercises were all kept; duplicates use numeric suffixes (e.g. count_even_odd_1.py, count_even_odd_2.py).
- Files in 09_Projects were kept but not repaired or deleted. calculator_with_errors.py in 08_Mini_Projects also has a syntax error in the original code.
- Some old filenames were misleading: age_check.py actually counts even/odd numbers, and the largest.py draws with turtle. Names here follow the actual code.
- Every OpenCV project runs without downloaded assets: missing images fall back to a generated sample, and a supplied path is used when readable.
- Every NLP project runs without downloads, API keys or datasets. Each one is a single file with built-in sample text, and its README shows real example output.
- Every speech-processing project runs without downloads, API keys, datasets or a microphone. Each one generates synthetic audio with `numpy`, and its README shows real captured output.

## OpenCV projects (12_OpenCV_Projects)

The OpenCV workbook is progressive. Each level has 50 numbered files and its own
copy of `_helpers.py`, so any level folder can be run or moved on its own.

| Folder | Projects | What it covers |
| --- | ---: | --- |
| [`01_Basic`](12_OpenCV_Projects/01_Basic/README.md) | 50 | Loading, colour channels, drawing, crops, resizing, warps, thresholds, blur and edges |
| [`02_Normal`](12_OpenCV_Projects/02_Normal/README.md) | 50 | Histograms, morphology, contours, corners and features, Hough, template matching, warps, motion |
| [`03_Advanced`](12_OpenCV_Projects/03_Advanced/README.md) | 50 | Document scanning, OMR, plates and lanes, segmentation, HDR, stitching, calibration, tracking, counters, QR |

Run a project from inside its level folder:

```powershell
cd 12_OpenCV_Projects\01_Basic
python 01_load_and_show.py
python 26_crop_region.py C:\photos\cat.jpg
```

Every file defines `main(path=None, show=True)` and returns the processed image.
`show=False` runs headless, which is how all 150 files are smoke-tested. See
`12_OpenCV_Projects/README.md` for the complete project list and descriptions.


## NLP projects (13_NLP_Projects)

The NLP workbook mirrors the OpenCV layout: three levels, 50 numbered projects
per level, one folder per project with the script and its own README.

| Folder | Projects | What it covers |
| --- | ---: | --- |
| `01_Basic` | 50 | Tokenization, cleaning, regex extraction, counting, string transforms, simple statistics |
| `02_Normal` | 50 | N-grams, TF-IDF, similarity, stemming, POS rules, readability, retrieval, phonetics |
| `03_Advanced` | 50 | Classifiers, HMMs, embeddings, topic models, clustering, tokenizers, evaluation, attention |

Run a project from inside its folder:

```powershell
cd 13_NLP_Projects\01_Basic\01_tokenize_words
python tokenize_words.py
```

All projects use the Python standard library. A handful of Advanced demos
(embeddings, attention, topic models) also use `numpy`. Every script has a
built-in sample text and prints a readable report, so no downloads or API keys
are needed. See `13_NLP_Projects/README.md` for the complete catalogue with a
link to every project README.


## Speech processing projects (14_Speech_Processing_Projects)

The speech workbook extends the same layout to four levels, with 50 numbered
projects per level and one folder per project containing the script and its
own README.

| Folder | Projects | What it covers |
| --- | ---: | --- |
| `01_Basic` | 50 | Tone and noise generation, WAV I/O, editing, channels, resampling, RMS, ZCR, echo |
| `02_Intermediate` | 50 | Framing, windowing, STFT, spectrograms, Mel features, FIR filters, VAD, pitch |
| `03_Advanced` | 50 | MFCCs, LPC and formants, cepstrum, spectral subtraction, GMM/HMM, DTW, classification |
| `04_Expert` | 50 | Pipelines, enhancement, vocoders, TTS, keyword spotting, speaker ID, end-to-end systems |

Run a project from inside its folder:

```powershell
cd 14_Speech_Processing_Projects\01_Basic\01_generate_sine_wave
python generate_sine_wave.py
```

Every project uses `numpy` plus the Python standard library and synthesizes its
own audio, so no microphone, downloaded WAV files or API keys are needed. Each
script prints a readable report, and its README shows real captured output plus
previous/next navigation. See `14_Speech_Processing_Projects/README.md` for the
complete catalogue with a link to every project README.


## Original file -> New file
| Original | New |
| --- | --- |
| agechecker.py | 03_Conditions/age_check_1.py |
| age_check.py | 04_Loops_Iteration/count_even_odd_1.py |
| age_checker.py | 03_Conditions/age_check_2.py |
| area.py | 01_Hello_Variables/circle_area_fixed.py |
| areaInput.py | 02_Input_Types/circle_area_input_1.py |
| Arithmetic.py | 03_Conditions/arithmetic_operator_selector.py |
| Arrayex1.py | 06_Lists_Strings_Matrices/list_append.py |
| Arrayex2.py | 06_Lists_Strings_Matrices/list_remove_pop.py |
| Arrayex3.py | 06_Lists_Strings_Matrices/list_iterate_fruits.py |
| Arrayex4.py | 06_Lists_Strings_Matrices/list_max.py |
| Arrayex5.py | 06_Lists_Strings_Matrices/list_sum.py |
| Arrayex6.py | 06_Lists_Strings_Matrices/list_count_value.py |
| Arrayex7.py | 06_Lists_Strings_Matrices/list_reverse.py |
| Arrayex8.py | 06_Lists_Strings_Matrices/list_unique_values.py |
| average.py | 02_Input_Types/five_scores_average.py |
| average1.py | 03_Conditions/age_check_3.py |
| bank.py | 08_Mini_Projects/banking_system_1.py |
| Banking.py | 08_Mini_Projects/banking_system_2.py |
| calcuator.py | 01_Hello_Variables/sum_three_numbers.py |
| CalculationEercise_T.py | 01_Hello_Variables/multiply_sum_of_two.py |
| check.py | 04_Loops_Iteration/count_even_odd_2.py |
| condition_1.py | 03_Conditions/dice_roll_until_six.py |
| createfolder.py | 08_Mini_Projects/folder_create_delete.py |
| ddf.py | 09_Projects/broken_even_odd_check_1.py |
| elif.py | 03_Conditions/number_sign_check.py |
| eo.py | 04_Loops_Iteration/count_even_odd_3.py |
| errorCorrection.py | 02_Input_Types/myanmar_paragraph_practice.py |
| evenodd.py | 03_Conditions/even_odd_range.py |
| ex 13.py | 02_Input_Types/pizza_slices_left.py |
| ex 14.py | 02_Input_Types/next_birthday_age.py |
| ex 16.py | 01_Hello_Variables/days_to_time_units.py |
| ex 17.py | 03_Conditions/sort_two_numbers.py |
| ex 18.py | 03_Conditions/range_10_to_20_check.py |
| ex 19.py | 03_Conditions/favorite_colour.py |
| ex 20.py | 03_Conditions/rights_by_age.py |
| ex 21.py | 03_Conditions/compare_number_to_100.py |
| ex 22.py | 01_Hello_Variables/standard_library_demo.py |
| ex 4.py | 01_Hello_Variables/count_digits.py |
| ex 7.py | 03_Conditions/rooms_for_attendees.py |
| EX1.PY | 06_Lists_Strings_Matrices/iterate_word_characters.py |
| ex10.py | 05_Functions/rectangle_area_perimeter.py |
| ex11.py | 09_Projects/incomplete_user_menu.py |
| ex12.py | 09_Projects/count_female_broken.py |
| ex15.py | 02_Input_Types/split_dinner_cost.py |
| ex2.py | 06_Lists_Strings_Matrices/reverse_string.py |
| ex22.py | 03_Conditions/cinema_ticket_price.py |
| ex23.py | 03_Conditions/grade_by_mark.py |
| ex3.py | 06_Lists_Strings_Matrices/find_largest_in_list.py |
| ex4.py | 04_Loops_Iteration/average_student_marks.py |
| ex4_matrix.py | 06_Lists_Strings_Matrices/matrix_addition_1.py |
| ex5.py | 04_Loops_Iteration/input_until_over_20.py |
| ex6.py | 01_Hello_Variables/random_number_1.py |
| ex7.py | 06_Lists_Strings_Matrices/string_upper_lower.py |
| ex8.py | 06_Lists_Strings_Matrices/filter_passing_results.py |
| ex9.py | 05_Functions/rectangle_area_function.py |
| examresultbylist.py | 06_Lists_Strings_Matrices/exam_result_by_list.py |
| exe1.py | 01_Hello_Variables/add_numbers_vs_strings.py |
| exercise2 | 01_Hello_Variables/hello_name_sample.py |
| Factorial_calculation.py | 05_Functions/factorial_iterative.py |
| fibonacci.py | 04_Loops_Iteration/fibonacci_sequence.py |
| filehandling.txt | 09_Projects/empty_filehandling.txt |
| First Program.py | 01_Hello_Variables/hello_world_first_program.py |
| For Loop.py | 04_Loops_Iteration/powers_of_two_for_loop.py |
| forloop.py | 04_Loops_Iteration/odd_numbers_step_range.py |
| functionreturn.py | 05_Functions/return_subtract.py |
| function_return.py | 05_Functions/return_add_input.py |
| function_void.py | 05_Functions/void_add_input.py |
| funvoid.py | 05_Functions/void_add_fixed_1.py |
| funvoid_1.py | 05_Functions/void_add_fixed_2.py |
| fun_return.py | 05_Functions/return_add_fixed.py |
| fun_void.py | 05_Functions/void_add_hardcoded.py |
| hazel.py | 05_Functions/void_add_hazel.py |
| hello.py | 02_Input_Types/name_input_greeting.py |
| Hello1.py | 02_Input_Types/sum_two_inputs_1.py |
| hello2.py | 09_Projects/empty_hello2.py |
| hello3.py | 01_Hello_Variables/hello_world_1.py |
| hello4.py | 02_Input_Types/name_age_greeting.py |
| hello7.py | 09_Projects/incomplete_hello7.py |
| helloword.py | 01_Hello_Variables/hello_world_2.py |
| Hello_1.py | 02_Input_Types/sum_two_inputs_2.py |
| Hello_2.py | 09_Projects/incomplete_counter.py |
| hello_2a.py | 02_Input_Types/circle_area_input_2.py |
| hello_3.py | 02_Input_Types/sum_two_inputs_3.py |
| HL.py | 02_Input_Types/sum_two_inputs_4.py |
| ifelse2.py | 03_Conditions/temperature_message.py |
| ifelse3.py | 03_Conditions/discount_total.py |
| inputError_T.py | 02_Input_Types/name_order_practice.py |
| inputLongString.py | 02_Input_Types/name_age_long_string.py |
| Iteration_1.py | 04_Loops_Iteration/countdown_range.py |
| Iteration_Exercise.py | 04_Loops_Iteration/even_numbers_1_to_9.py |
| iteration_Exercise_4.py | 09_Projects/incomplete_iteration.py |
| list.py | 06_Lists_Strings_Matrices/list_basics.py |
| list1.py | 06_Lists_Strings_Matrices/list_practice.py |
| Logical Operator.py | 03_Conditions/logical_and_demo.py |
| Logical_2.py | 03_Conditions/largest_of_three.py |
| Logical_Operator.py | 03_Conditions/compare_two_numbers.py |
| logical_Operator_1.py | 03_Conditions/age_check_logical.py |
| Logical_Operator_2.py | 03_Conditions/number_word_1_to_3.py |
| loop.py | 04_Loops_Iteration/print_1_to_99.py |
| main.py | 09_Projects/pycharm_sample_main.py |
| matrix.py | 06_Lists_Strings_Matrices/matrix_addition_2.py |
| matrix1.py | 06_Lists_Strings_Matrices/matrix_addition_3.py |
| multable.py | 04_Loops_Iteration/multiplication_table_1.py |
| multiplicat.py | 04_Loops_Iteration/multiplication_table_2.py |
| multiplication table.py | 04_Loops_Iteration/multiplication_table_3.py |
| multiplication_1.py | 04_Loops_Iteration/multiplication_table_4.py |
| multiplication_table.py | 04_Loops_Iteration/multiplication_table_5.py |
| multi_1.py | 04_Loops_Iteration/multiplication_table_6.py |
| myname_1.py | 07_Turtle_Graphics/turtle_name_letters_1.py |
| name.py | 02_Input_Types/name_greeting_2.py |
| nayyanhtunmaster4test.py | 09_Projects/broken_even_odd_check_2.py |
| nestlists.py | 09_Projects/empty_nested_lists.py |
| note.py | 09_Projects/empty_note.py |
| odd even.py | 04_Loops_Iteration/count_even_odd_4.py |
| oddeven.py | 04_Loops_Iteration/count_even_odd_5.py |
| oddevenT.py | 04_Loops_Iteration/even_odd_1_to_100.py |
| openf.py | 08_Mini_Projects/file_append_and_read.py |
| ownprogram.py | 09_Projects/empty_own_program.py |
| pythonturtle.py | 07_Turtle_Graphics/turtle_forward_1.py |
| python_Exercise_3.py | 04_Loops_Iteration/step_range_0_to_9.py |
| q2.py | 03_Conditions/even_odd_input_1.py |
| range.py | 04_Loops_Iteration/range_examples.py |
| rectanglearea.py | 02_Input_Types/rectangle_area_input_2.py |
| return.py | 05_Functions/return_multiply.py |
| selection.py | 03_Conditions/compare_two_inputs.py |
| sf.py | 01_Hello_Variables/add_numbers_vs_strings_2.py |
| simple_calculator.py | 08_Mini_Projects/simple_calculator.py |
| SK.py | 02_Input_Types/name_place_input.py |
| sktest.txt | 08_Mini_Projects/sktest.txt |
| star.py | 07_Turtle_Graphics/turtle_star.py |
| sum.py | 01_Hello_Variables/multiply_sum_by_five.py |
| Test.py | 08_Mini_Projects/traffic_light_microbit.py |
| testpt.py | 01_Hello_Variables/add_two_hardcoded.py |
| testsk.py | 09_Projects/incomplete_number_input.py |
| test_turtle.py | 07_Turtle_Graphics/turtle_colored_spiral.py |
| the largest.py | 07_Turtle_Graphics/turtle_draw_shape.py |
| triangle.py | 07_Turtle_Graphics/turtle_triangle_filled.py |
| triangle1.py | 07_Turtle_Graphics/turtle_square_blue.py |
| turtle.py | 07_Turtle_Graphics/turtle_forward_2.py |
| turtle_exe1.py | 07_Turtle_Graphics/turtle_square_red_blue.py |
| turtle_exe2.py | 07_Turtle_Graphics/turtle_colorful_pattern.py |
| turtle_random.py | 07_Turtle_Graphics/turtle_name_letters_2.py |
| variable.py | 01_Hello_Variables/player_info_variables.py |
| variable2.py | 01_Hello_Variables/robot_variables.py |
| variable_ex1.py | 01_Hello_Variables/personal_info_variables.py |
| vowels count.py | 06_Lists_Strings_Matrices/count_vowels_1.py |
| Vowels.py | 06_Lists_Strings_Matrices/count_vowels_broken.py |
| vowelscount.py | 06_Lists_Strings_Matrices/count_vowels_2.py |
| vowles.py | 06_Lists_Strings_Matrices/count_vowels_3.py |
| weight while loop.py | 04_Loops_Iteration/weight_total_while_loop.py |
| whileloop.py | 04_Loops_Iteration/while_else_example.py |
| whileloop1.py | 04_Loops_Iteration/while_number_patterns.py |
| whileloop2.py | 04_Loops_Iteration/password_retry_loop.py |
| wordIndex.py | 06_Lists_Strings_Matrices/string_indexing_slicing.py |

## Added practice files

Folders 01-08 now contain 45 files each. All new files are interactive: they ask for input and print or draw a result. Folder 09 stays as the archive for broken/empty originals.

### 01_Hello_Variables (45 files)

- `add_two_numbers.py`
- `area_of_rectangle.py`
- `area_of_square.py`
- `average_of_three.py`
- `celsius_to_fahrenheit.py`
- `count_digits_input.py`
- `cube_a_number.py`
- `digit_sum.py`
- `discount_price.py`
- `divide_two_numbers.py`
- `fahrenheit_to_celsius.py`
- `favorite_number_echo.py`
- `full_name_parts.py`
- `greet_user_by_name.py`
- `kilometers_to_miles.py`
- `miles_to_kilometers.py`
- `minutes_to_hours.py`
- `multiply_two_numbers.py`
- `perimeter_of_rectangle.py`
- `perimeter_of_square.py`
- `price_with_tax.py`
- `remainder_calculator.py`
- `reverse_number.py`
- `seconds_to_hms.py`
- `simple_interest.py`
- `square_a_number.py`
- `subtract_two_numbers.py`

### 02_Input_Types (45 files)

- `count_characters.py`
- `count_substring.py`
- `count_words.py`
- `email_parts.py`
- `f_string_profile.py`
- `find_substring.py`
- `first_last_character.py`
- `greet_full_name.py`
- `initials_from_name.py`
- `input_age_next_year.py`
- `input_city_country.py`
- `input_two_numbers_types.py`
- `join_words.py`
- `palindrome_word.py`
- `parse_float.py`
- `parse_integer.py`
- `remove_spaces.py`
- `replace_word.py`
- `split_csv_input.py`
- `string_compare.py`
- `string_contains.py`
- `string_length_compare.py`
- `strip_whitespace.py`
- `title_case_input.py`
- `type_report.py`
- `upper_lower_input.py`
- `vowel_or_consonant.py`

### 03_Conditions (45 files)

- `discount_by_amount.py`
- `divisible_by_3_and_5.py`
- `driving_eligibility.py`
- `even_or_odd.py`
- `exam_pass_fail.py`
- `grade_points.py`
- `leap_year.py`
- `login_access.py`
- `max_of_three.py`
- `max_of_two.py`
- `min_of_three.py`
- `month_days.py`
- `number_range_check.py`
- `operator_calculator.py`
- `positive_negative_zero.py`
- `shipping_cost.py`
- `temperature_advice.py`
- `ticket_price_by_age.py`
- `traffic_light_action.py`
- `triangle_type.py`
- `weekday_name.py`

### 04_Loops_Iteration (45 files)

- `average_until_done.py`
- `count_down_from.py`
- `count_up_to.py`
- `count_vowels_loop.py`
- `custom_multiplication_table.py`
- `even_sum_to_n.py`
- `factorial_input.py`
- `fibonacci_terms.py`
- `guess_number_loop.py`
- `largest_until_zero.py`
- `nested_star_pattern.py`
- `odd_sum_to_n.py`
- `pin_retry_loop.py`
- `prime_check_loop.py`
- `pyramid_pattern.py`
- `reverse_number_loop.py`
- `sum_1_to_n.py`
- `sum_until_zero.py`
- `while_countdown.py`

### 05_Functions (45 files)

- `add_two_function.py`
- `area_circle_function.py`
- `area_rectangle_function.py`
- `area_triangle_function.py`
- `average_function.py`
- `celsius_to_fahrenheit_function.py`
- `count_vowels_function.py`
- `discount_function.py`
- `divide_two_function.py`
- `even_odd_function.py`
- `factorial_function.py`
- `fahrenheit_to_celsius_function.py`
- `fibonacci_function.py`
- `full_name_function.py`
- `gcd_function.py`
- `grade_function.py`
- `greet_function.py`
- `initial_function.py`
- `is_palindrome_function.py`
- `is_prime_function.py`
- `km_to_miles_function.py`
- `lcm_function.py`
- `leap_year_function.py`
- `list_max_function.py`
- `list_sum_function.py`
- `max_function.py`
- `min_function.py`
- `multiply_two_function.py`
- `perimeter_rectangle_function.py`
- `power_function.py`
- `reverse_string_function.py`
- `simple_interest_function.py`
- `subtract_two_function.py`

### 06_Lists_Strings_Matrices (45 files)

- `char_count_dict.py`
- `list_average_input.py`
- `list_count_input.py`
- `list_even_odd_split.py`
- `list_from_input.py`
- `list_max_min_input.py`
- `list_of_words.py`
- `list_remove_input.py`
- `list_reverse_input.py`
- `list_sort_input.py`
- `list_sum_input.py`
- `list_unique_input.py`
- `matrix_add_input.py`
- `matrix_diagonal_sum.py`
- `matrix_from_input.py`
- `matrix_transpose.py`
- `nested_list_flatten.py`
- `string_index_input.py`
- `string_slice_input.py`
- `tuple_vs_list.py`
- `word_frequency.py`

### 07_Turtle_Graphics (45 files)

- `turtle_arrow.py`
- `turtle_checkerboard.py`
- `turtle_circle_radius.py`
- `turtle_clock_face.py`
- `turtle_color_cycle.py`
- `turtle_compass.py`
- `turtle_concentric_circles.py`
- `turtle_coordinate_game.py`
- `turtle_dashed_line.py`
- `turtle_decagon_input.py`
- `turtle_dot_grid.py`
- `turtle_flower.py`
- `turtle_grid.py`
- `turtle_hexagon_input.py`
- `turtle_house.py`
- `turtle_line_length.py`
- `turtle_lollipop.py`
- `turtle_maze_path.py`
- `turtle_octagon_input.py`
- `turtle_pentagon_input.py`
- `turtle_rainbow_lines.py`
- `turtle_random_walk.py`
- `turtle_rectangle_input.py`
- `turtle_snowflake.py`
- `turtle_spiral_lines.py`
- `turtle_spiral_squares.py`
- `turtle_spiral_triangle.py`
- `turtle_square_input.py`
- `turtle_star_input.py`
- `turtle_text_name.py`
- `turtle_tree.py`
- `turtle_triangle_input.py`
- `turtle_wave.py`
- `turtle_zigzag.py`

### 08_Mini_Projects (45 files)

- `alarm_reminder.py`
- `atm_simulation.py`
- `bank_account_v2.py`
- `blackjack_simple.py`
- `bmi_calculator.py`
- `calculator_cli.py`
- `calorie_tracker.py`
- `card_draw.py`
- `contact_book.py`
- `currency_converter.py`
- `dice_game.py`
- `employee_payroll.py`
- `expense_tracker.py`
- `grade_book.py`
- `grid_navigation.py`
- `habit_tracker.py`
- `hangman.py`
- `inventory_manager.py`
- `library_catalog.py`
- `number_guessing_game.py`
- `password_generator.py`
- `password_strength.py`
- `pomodoro_timer.py`
- `quiz_game.py`
- `recipe_cost.py`
- `restaurant_order.py`
- `rock_paper_scissors.py`
- `sales_report.py`
- `sleep_tracker.py`
- `student_registry.py`
- `survey_analysis.py`
- `tic_tac_toe.py`
- `ticket_booking.py`
- `todo_list.py`
- `treasure_hunt.py`
- `unit_converter.py`
- `vote_counter.py`
- `weather_advisor.py`

## Latest expansion

- `10_Turtle` now has 150 files: 28 renamed drawings + 122 new interactive turtle scripts.
- `08_Mini_Projects` now has 150 files: 45 renamed projects + 105 new working projects.
- `09_Projects` is the archive folder (the old broken/empty files); it was not expanded.

### Turtle renames

| Old name | New name |
| --- | --- |
| cat.py | cat_drawing.py |
| ex1.py | turtle_colour_moves.py |
| ex10(L shape).py | l_shape.py |
| ex11(car).py | simple_car.py |
| ex12(detail car).py | detailed_car.py |
| ex2(square).py | square_outline.py |
| ex3(triangle).py | triangle_outline.py |
| ex4(pentagon).py | pentagon_outline.py |
| ex5(circle).py | blue_circle.py |
| ex6(color_fill).py | filled_circle.py |
| ex7(Draw_flower).py | rotating_circle_flower.py |
| ex8(Star).py | double_star.py |
| ex9(Draw_House).py | filled_house.py |
| exe5.py | empty_exercise_5.py |
| flower2.py | purple_pink_flower.py |
| flower3.py | rainbow_spiral.py |
| flower4.py | flower_with_stem.py |
| heart.py | filled_heart.py |
| hypno.py | concentric_circle_spiral.py |
| q2.py | blue_spiral_pattern.py |
| robot.py | robot_drawing.py |
| shape.py | star_spiral.py |
| sunflower.py | sunflower_spiral.py |
| sunpattern.py | sun_rays_pattern.py |
| turtle7.py | cyan_sun_pattern.py |
| turtle8.py | blue_angular_spiral.py |
| turtleexe1.py | turtle_icon_colour_demo.py |
| turtleflower2.py | rotating_blue_circles.py |

### Project renames

| Old name | New name |
| --- | --- |
| alarm_reminder.py | alarm_clock_reminder.py |
| atm_simulation.py | atm_withdrawal_simulator.py |
| banking_system_1.py | banking_system_basic.py |
| banking_system_2.py | banking_system_alternate.py |
| bank_account_v2.py | bank_account_manager.py |
| blackjack_simple.py | simple_blackjack_game.py |
| bmi_calculator.py | bmi_health_calculator.py |
| calculator_cli.py | command_line_calculator.py |
| calorie_tracker.py | daily_calorie_tracker.py |
| card_draw.py | playing_card_drawer.py |
| contact_book.py | phone_contact_book.py |
| currency_converter.py | usd_currency_converter.py |
| dice_game.py | dice_roll_game.py |
| employee_payroll.py | employee_payroll_calculator.py |
| expense_tracker.py | daily_expense_tracker.py |
| file_append_and_read.py | file_notes_app.py |
| folder_create_delete.py | folder_setup_utility.py |
| grade_book.py | student_grade_book.py |
| grid_navigation.py | grid_navigation_game.py |
| habit_tracker.py | weekly_habit_tracker.py |
| hangman.py | hangman_word_game.py |
| inventory_manager.py | stock_inventory_manager.py |
| library_catalog.py | library_book_catalog.py |
| number_guessing_game.py | number_guess_game.py |
| password_generator.py | random_password_generator.py |
| password_strength.py | password_strength_checker.py |
| pomodoro_timer.py | pomodoro_focus_timer.py |
| quiz_game.py | general_knowledge_quiz.py |
| recipe_cost.py | recipe_cost_calculator.py |
| restaurant_order.py | restaurant_order_system.py |
| rock_paper_scissors.py | rock_paper_scissors_game.py |
| sales_report.py | sales_total_report.py |
| simple_calculator.py | calculator_with_errors.py |
| sktest.txt | sample_notes.txt |
| sleep_tracker.py | sleep_hours_tracker.py |
| student_registry.py | student_registry_app.py |
| survey_analysis.py | customer_survey_analyser.py |
| ticket_booking.py | seat_ticket_booking.py |
| tic_tac_toe.py | tic_tac_toe_game.py |
| todo_list.py | task_todo_list.py |
| traffic_light_microbit.py | microbit_traffic_light.py |
| treasure_hunt.py | treasure_hunt_game.py |
| unit_converter.py | measurement_unit_converter.py |
| vote_counter.py | election_vote_counter.py |
| weather_advisor.py | weather_clothing_advisor.py |

### New turtle files

- `animal_bird.py`
- `animal_butterfly.py`
- `animal_cat.py`
- `animal_dog.py`
- `animal_fish.py`
- `animal_owl.py`
- `animal_snail.py`
- `animal_spider.py`
- `art_fractal_tree.py`
- `art_golden_spiral.py`
- `art_kaleidoscope_1.py`
- `art_kaleidoscope_2.py`
- `art_kaleidoscope_3.py`
- `art_mandala_1.py`
- `art_mandala_2.py`
- `art_mandala_3.py`
- `art_mandala_4.py`
- `art_mandala_5.py`
- `art_rose_curve.py`
- `art_tessellation_1.py`
- `art_tessellation_2.py`
- `checkerboard_2x2.py`
- `checkerboard_3x3.py`
- `cluster_circle.py`
- `cluster_dot.py`
- `cluster_hexagon.py`
- `cluster_line.py`
- `cluster_maze.py`
- `cluster_spiral.py`
- `cluster_square.py`
- `cluster_star.py`
- `cluster_triangle.py`
- `cluster_wave.py`
- `grid_2x2.py`
- `grid_3x3.py`
- `grid_4x4.py`
- `letter_a.py`
- `letter_b.py`
- `letter_c.py`
- `letter_d.py`
- `letter_e.py`
- `letter_f.py`
- `nature_daisy.py`
- `nature_flower_petals.py`
- `nature_leaf.py`
- `nature_moon.py`
- `nature_mountain.py`
- `nature_pine_tree.py`
- `nature_rainbow.py`
- `nature_rose.py`
- `nature_snowflake.py`
- `nature_sun.py`
- `nature_sunflower.py`
- `nature_tree.py`
- `pattern_colour_stripes.py`
- `pattern_criss_cross.py`
- `pattern_dashed_line.py`
- `pattern_nested_angles.py`
- `pattern_radial_lines.py`
- `pattern_spiral_lines.py`
- `pattern_wave_line.py`
- `pattern_zigzag.py`
- `polygon_03_triangle.py`
- `polygon_04_square.py`
- `polygon_05_pentagon.py`
- `polygon_06_hexagon.py`
- `polygon_07_heptagon.py`
- `polygon_08_octagon.py`
- `polygon_09_nonagon.py`
- `polygon_10_decagon.py`
- `polygon_11_undecagon.py`
- `polygon_12_dodecagon.py`
- `polygon_13_tridecagon.py`
- `polygon_14_tetradecagon.py`
- `polygon_15_pentadecagon.py`
- `polygon_16_hexadecagon.py`
- `ring_circle_fan.py`
- `ring_concentric_circles.py`
- `ring_dotted_circle.py`
- `ring_looped_circles.py`
- `spiral_fan_drawing.py`
- `spiral_hexagon_drawing.py`
- `spiral_line_drawing.py`
- `spiral_pentagon_drawing.py`
- `spiral_square_drawing.py`
- `spiral_star_drawing.py`
- `spiral_triangle_drawing.py`
- `spiral_wave_drawing.py`
- `star_05_point.py`
- `star_06_point.py`
- `star_07_point.py`
- `star_08_point.py`
- `star_09_point.py`
- `star_10_point.py`
- `symbol_arrow.py`
- `symbol_crescent.py`
- `symbol_cross.py`
- `symbol_diamond.py`
- `symbol_heart.py`
- `symbol_shield.py`
- `symbol_star_fill.py`
- `symbol_triangle_fill.py`
- `tool_clock_face.py`
- `tool_compass_rose.py`
- `tool_coordinate_axes.py`
- `tool_graph_paper.py`
- `tool_protractor.py`
- `tool_random_walk.py`
- `tool_ruler.py`
- `tool_turtle_race.py`
- `vehicle_airplane.py`
- `vehicle_boat.py`
- `vehicle_bridge.py`
- `vehicle_bus.py`
- `vehicle_car.py`
- `vehicle_house.py`
- `vehicle_lighthouse.py`
- `vehicle_rocket.py`
- `vehicle_ship.py`
- `vehicle_train.py`
- `vehicle_truck.py`
- `vehicle_windmill.py`

### New project files

- `biz_break_even.py`
- `biz_cinema_booking.py`
- `biz_customer_feedback.py`
- `biz_delivery_fee.py`
- `biz_flight_booking.py`
- `biz_hotel_booking.py`
- `biz_invoice.py`
- `biz_membership_fee.py`
- `biz_menu_order.py`
- `biz_order_discount.py`
- `biz_order_summary.py`
- `biz_parking_fee.py`
- `biz_profit_loss.py`
- `biz_salary_breakdown.py`
- `biz_sales_target.py`
- `biz_shopping_cart.py`
- `biz_subscription_plan.py`
- `biz_survey_summary.py`
- `biz_tax_bracket.py`
- `biz_taxi_fare.py`
- `calc_area_circle.py`
- `calc_area_rectangle.py`
- `calc_area_triangle.py`
- `calc_compound_interest.py`
- `calc_density.py`
- `calc_discount_amount.py`
- `calc_distance.py`
- `calc_energy.py`
- `calc_force.py`
- `calc_fuel_cost.py`
- `calc_perimeter_rectangle.py`
- `calc_power.py`
- `calc_simple_interest.py`
- `calc_speed.py`
- `calc_tax_amount.py`
- `calc_time.py`
- `calc_tip_amount.py`
- `calc_volume_cube.py`
- `calc_volume_cylinder.py`
- `calc_wage.py`
- `data_char_frequency.py`
- `data_even_odd_count.py`
- `data_grade_distribution.py`
- `data_matrix_sum.py`
- `data_matrix_transpose.py`
- `data_min_max_index.py`
- `data_moving_average.py`
- `data_number_stats.py`
- `data_percentage.py`
- `data_positive_negative_count.py`
- `data_rank_scores.py`
- `data_running_total.py`
- `data_sorted_words.py`
- `data_unique_values.py`
- `data_word_frequency.py`
- `file_append_note.py`
- `file_copy_text.py`
- `file_count_words.py`
- `file_csv_writer.py`
- `file_load_list.py`
- `file_read_lines.py`
- `file_replace_text.py`
- `file_save_list.py`
- `file_search_text.py`
- `file_write_lines.py`
- `game_card_pick.py`
- `game_coin_flip.py`
- `game_dice_roll.py`
- `game_guess_word.py`
- `game_high_low.py`
- `game_ladder.py`
- `game_lucky_number.py`
- `game_math_quiz.py`
- `game_multiplication_quiz.py`
- `game_odd_even_bet.py`
- `game_rock_paper_scissors_lite.py`
- `game_simon_says.py`
- `game_treasure_map.py`
- `game_trivia_quiz.py`
- `game_word_scramble.py`
- `misc_bmi_report.py`
- `misc_expense_summary.py`
- `misc_todo_menu.py`
- `misc_unit_converter_lite.py`
- `misc_weather_report.py`
- `util_char_count.py`
- `util_countdown.py`
- `util_csv_split.py`
- `util_date_info.py`
- `util_email_check.py`
- `util_json_print.py`
- `util_list_duplicates.py`
- `util_list_merge.py`
- `util_list_search.py`
- `util_list_sorter.py`
- `util_name_initial.py`
- `util_name_title.py`
- `util_palindrome_check.py`
- `util_password_check.py`
- `util_phone_check.py`
- `util_random_pick.py`
- `util_random_sample.py`
- `util_stopwatch.py`
- `util_time_info.py`
- `util_word_count.py`

## Turtle grouping: old root file -> new grouped file

| Theme folder | Old file | New file (easy -> hard) |
| --- | --- | --- |
| 01_Basic_Shapes | triangle_outline.py | 01_triangle_outline.py |
| 01_Basic_Shapes | square_outline.py | 02_square_outline.py |
| 01_Basic_Shapes | pentagon_outline.py | 03_pentagon_outline.py |
| 01_Basic_Shapes | l_shape.py | 04_l_shape.py |
| 01_Basic_Shapes | polygon_03_triangle.py | 05_polygon_3_sides.py |
| 01_Basic_Shapes | polygon_04_square.py | 06_polygon_4_sides.py |
| 01_Basic_Shapes | polygon_05_pentagon.py | 07_polygon_5_sides.py |
| 01_Basic_Shapes | polygon_06_hexagon.py | 08_polygon_6_sides.py |
| 01_Basic_Shapes | polygon_07_heptagon.py | 09_polygon_7_sides.py |
| 01_Basic_Shapes | polygon_08_octagon.py | 10_polygon_8_sides.py |
| 01_Basic_Shapes | polygon_09_nonagon.py | 11_polygon_9_sides.py |
| 01_Basic_Shapes | polygon_10_decagon.py | 12_polygon_10_sides.py |
| 01_Basic_Shapes | polygon_11_undecagon.py | 13_polygon_11_sides.py |
| 01_Basic_Shapes | polygon_12_dodecagon.py | 14_polygon_12_sides.py |
| 01_Basic_Shapes | polygon_13_tridecagon.py | 15_polygon_13_sides.py |
| 01_Basic_Shapes | polygon_14_tetradecagon.py | 16_polygon_14_sides.py |
| 01_Basic_Shapes | polygon_15_pentadecagon.py | 17_polygon_15_sides.py |
| 01_Basic_Shapes | polygon_16_hexadecagon.py | 18_polygon_16_sides.py |
| 01_Basic_Shapes | star_05_point.py | 19_star_5_points.py |
| 01_Basic_Shapes | star_06_point.py | 20_star_6_points.py |
| 01_Basic_Shapes | star_07_point.py | 21_star_7_points.py |
| 01_Basic_Shapes | star_08_point.py | 22_star_8_points.py |
| 01_Basic_Shapes | star_09_point.py | 23_star_9_points.py |
| 01_Basic_Shapes | star_10_point.py | 24_star_10_points.py |
| 01_Basic_Shapes | double_star.py | 25_double_star.py |
| 01_Basic_Shapes | blue_circle.py | 26_blue_circle.py |
| 01_Basic_Shapes | filled_circle.py | 27_filled_circle.py |
| 01_Basic_Shapes | filled_heart.py | 28_filled_heart.py |
| 01_Basic_Shapes | filled_house.py | 29_filled_house.py |
| 02_Symbols | symbol_arrow.py | 01_arrow.py |
| 02_Symbols | symbol_cross.py | 02_cross.py |
| 02_Symbols | symbol_triangle_fill.py | 03_filled_triangle.py |
| 02_Symbols | symbol_diamond.py | 04_diamond.py |
| 02_Symbols | symbol_crescent.py | 05_crescent.py |
| 02_Symbols | symbol_heart.py | 06_heart.py |
| 02_Symbols | symbol_shield.py | 07_shield.py |
| 02_Symbols | symbol_star_fill.py | 08_filled_star.py |
| 03_Flowers_Nature | nature_leaf.py | 01_leaf.py |
| 03_Flowers_Nature | nature_moon.py | 02_moon.py |
| 03_Flowers_Nature | nature_rainbow.py | 03_rainbow.py |
| 03_Flowers_Nature | nature_sun.py | 04_sun.py |
| 03_Flowers_Nature | nature_snowflake.py | 05_snowflake.py |
| 03_Flowers_Nature | nature_mountain.py | 06_mountain.py |
| 03_Flowers_Nature | flower_with_stem.py | 07_flower_with_stem.py |
| 03_Flowers_Nature | nature_pine_tree.py | 08_pine_tree.py |
| 03_Flowers_Nature | nature_tree.py | 09_tree.py |
| 03_Flowers_Nature | nature_daisy.py | 10_daisy.py |
| 03_Flowers_Nature | nature_flower_petals.py | 11_flower_petals.py |
| 03_Flowers_Nature | purple_pink_flower.py | 12_purple_pink_flower.py |
| 03_Flowers_Nature | nature_rose.py | 13_rose.py |
| 03_Flowers_Nature | rotating_circle_flower.py | 14_rotating_circle_flower.py |
| 03_Flowers_Nature | nature_sunflower.py | 15_sunflower.py |
| 03_Flowers_Nature | sunflower_spiral.py | 16_sunflower_spiral.py |
| 03_Flowers_Nature | sun_rays_pattern.py | 17_sun_rays.py |
| 03_Flowers_Nature | cyan_sun_pattern.py | 18_cyan_sun.py |
| 04_Animals | animal_fish.py | 01_fish.py |
| 04_Animals | animal_bird.py | 02_bird.py |
| 04_Animals | animal_snail.py | 03_snail.py |
| 04_Animals | animal_cat.py | 04_cat.py |
| 04_Animals | cat_drawing.py | 05_cat_face.py |
| 04_Animals | animal_dog.py | 06_dog.py |
| 04_Animals | animal_owl.py | 07_owl.py |
| 04_Animals | animal_butterfly.py | 08_butterfly.py |
| 04_Animals | animal_spider.py | 09_spider.py |
| 05_Vehicles_Machines | vehicle_house.py | 01_house.py |
| 05_Vehicles_Machines | vehicle_boat.py | 02_boat.py |
| 05_Vehicles_Machines | vehicle_car.py | 03_car.py |
| 05_Vehicles_Machines | simple_car.py | 04_simple_car.py |
| 05_Vehicles_Machines | vehicle_bus.py | 05_bus.py |
| 05_Vehicles_Machines | vehicle_truck.py | 06_truck.py |
| 05_Vehicles_Machines | vehicle_train.py | 07_train.py |
| 05_Vehicles_Machines | vehicle_ship.py | 08_ship.py |
| 05_Vehicles_Machines | vehicle_airplane.py | 09_airplane.py |
| 05_Vehicles_Machines | vehicle_rocket.py | 10_rocket.py |
| 05_Vehicles_Machines | vehicle_windmill.py | 11_windmill.py |
| 05_Vehicles_Machines | vehicle_lighthouse.py | 12_lighthouse.py |
| 05_Vehicles_Machines | vehicle_bridge.py | 13_bridge.py |
| 05_Vehicles_Machines | detailed_car.py | 14_detailed_car.py |
| 05_Vehicles_Machines | robot_drawing.py | 15_robot.py |
| 06_Spirals_Rings | spiral_line_drawing.py | 01_line_spiral.py |
| 06_Spirals_Rings | spiral_wave_drawing.py | 02_wave_spiral.py |
| 06_Spirals_Rings | spiral_fan_drawing.py | 03_fan_spiral.py |
| 06_Spirals_Rings | spiral_triangle_drawing.py | 04_triangle_spiral.py |
| 06_Spirals_Rings | spiral_square_drawing.py | 05_square_spiral.py |
| 06_Spirals_Rings | spiral_pentagon_drawing.py | 06_pentagon_spiral.py |
| 06_Spirals_Rings | spiral_hexagon_drawing.py | 07_hexagon_spiral.py |
| 06_Spirals_Rings | spiral_star_drawing.py | 08_star_spiral.py |
| 06_Spirals_Rings | ring_dotted_circle.py | 09_dotted_circle_ring.py |
| 06_Spirals_Rings | ring_concentric_circles.py | 10_concentric_circles.py |
| 06_Spirals_Rings | concentric_circle_spiral.py | 11_concentric_circle_spiral.py |
| 06_Spirals_Rings | ring_circle_fan.py | 12_circle_fan.py |
| 06_Spirals_Rings | ring_looped_circles.py | 13_looped_circles.py |
| 06_Spirals_Rings | blue_spiral_pattern.py | 14_blue_spiral.py |
| 06_Spirals_Rings | blue_angular_spiral.py | 15_blue_angular_spiral.py |
| 06_Spirals_Rings | rainbow_spiral.py | 16_rainbow_spiral.py |
| 06_Spirals_Rings | rotating_blue_circles.py | 17_rotating_blue_circles.py |
| 06_Spirals_Rings | star_spiral.py | 18_star_spiral.py |
| 07_Patterns_Grids | grid_2x2.py | 01_grid_2x2.py |
| 07_Patterns_Grids | grid_3x3.py | 02_grid_3x3.py |
| 07_Patterns_Grids | grid_4x4.py | 03_grid_4x4.py |
| 07_Patterns_Grids | checkerboard_2x2.py | 04_checkerboard_2x2.py |
| 07_Patterns_Grids | checkerboard_3x3.py | 05_checkerboard_3x3.py |
| 07_Patterns_Grids | pattern_dashed_line.py | 06_dashed_line.py |
| 07_Patterns_Grids | pattern_zigzag.py | 07_zigzag.py |
| 07_Patterns_Grids | pattern_wave_line.py | 08_wave_line.py |
| 07_Patterns_Grids | pattern_radial_lines.py | 09_radial_lines.py |
| 07_Patterns_Grids | pattern_criss_cross.py | 10_criss_cross.py |
| 07_Patterns_Grids | pattern_nested_angles.py | 11_nested_angles.py |
| 07_Patterns_Grids | pattern_colour_stripes.py | 12_colour_stripes.py |
| 07_Patterns_Grids | pattern_spiral_lines.py | 13_spiral_lines.py |
| 07_Patterns_Grids | cluster_dot.py | 14_dot_cluster.py |
| 07_Patterns_Grids | cluster_line.py | 15_line_cluster.py |
| 07_Patterns_Grids | cluster_circle.py | 16_circle_cluster.py |
| 07_Patterns_Grids | cluster_triangle.py | 17_triangle_cluster.py |
| 07_Patterns_Grids | cluster_square.py | 18_square_cluster.py |
| 07_Patterns_Grids | cluster_hexagon.py | 19_hexagon_cluster.py |
| 07_Patterns_Grids | cluster_star.py | 20_star_cluster.py |
| 07_Patterns_Grids | cluster_wave.py | 21_wave_cluster.py |
| 07_Patterns_Grids | cluster_maze.py | 22_maze_cluster.py |
| 07_Patterns_Grids | cluster_spiral.py | 23_spiral_cluster.py |
| 08_Art_Mandalas | art_tessellation_1.py | 01_tessellation_1.py |
| 08_Art_Mandalas | art_tessellation_2.py | 02_tessellation_2.py |
| 08_Art_Mandalas | art_rose_curve.py | 03_rose_curve.py |
| 08_Art_Mandalas | art_golden_spiral.py | 04_golden_spiral.py |
| 08_Art_Mandalas | art_kaleidoscope_1.py | 05_kaleidoscope_1.py |
| 08_Art_Mandalas | art_kaleidoscope_2.py | 06_kaleidoscope_2.py |
| 08_Art_Mandalas | art_kaleidoscope_3.py | 07_kaleidoscope_3.py |
| 08_Art_Mandalas | art_mandala_1.py | 08_mandala_1.py |
| 08_Art_Mandalas | art_mandala_2.py | 09_mandala_2.py |
| 08_Art_Mandalas | art_mandala_3.py | 10_mandala_3.py |
| 08_Art_Mandalas | art_mandala_4.py | 11_mandala_4.py |
| 08_Art_Mandalas | art_mandala_5.py | 12_mandala_5.py |
| 08_Art_Mandalas | art_fractal_tree.py | 13_fractal_tree.py |
| 09_Tools_Demos | tool_coordinate_axes.py | 01_coordinate_axes.py |
| 09_Tools_Demos | tool_ruler.py | 02_ruler.py |
| 09_Tools_Demos | tool_clock_face.py | 03_clock_face.py |
| 09_Tools_Demos | tool_compass_rose.py | 04_compass_rose.py |
| 09_Tools_Demos | tool_protractor.py | 05_protractor.py |
| 09_Tools_Demos | tool_graph_paper.py | 06_graph_paper.py |
| 09_Tools_Demos | tool_turtle_race.py | 07_turtle_race.py |
| 09_Tools_Demos | tool_random_walk.py | 08_random_walk.py |
| 09_Tools_Demos | turtle_icon_colour_demo.py | 09_turtle_icon_colours.py |
| 09_Tools_Demos | turtle_colour_moves.py | 10_colour_moves.py |
| 09_Tools_Demos | empty_exercise_5.py | 11_decorative_star.py |
| 10_Letters_Basic | letter_a.py | 01_letter_a_easy.py |
| 10_Letters_Basic | letter_b.py | 02_letter_b_easy.py |
| 10_Letters_Basic | letter_c.py | 03_letter_c_easy.py |
| 10_Letters_Basic | letter_d.py | 04_letter_d_easy.py |
| 10_Letters_Basic | letter_e.py | 05_letter_e_easy.py |
| 10_Letters_Basic | letter_f.py | 06_letter_f_easy.py |
