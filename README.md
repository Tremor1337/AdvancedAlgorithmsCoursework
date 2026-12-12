# Advanced Algorithms Coursework

A Python collection of algorithmic solutions and data-processing exercises covering streaming algorithms, inverted indexes, multiprocessing, and weighted-graph search.

## Activities

1. **Middle-occurrence duplicate reduction** — two-pass streaming processing that retains the required middle occurrence of each number.
2. **Feature-based object classification** — inverted-index lookup that classifies unknown objects when enough features match known categories.
3. **Parallel name-frequency counting** — dynamically sized multiprocessing workers with chunk-boundary-safe text scanning.
4. **Railway route search** — Dijkstra's algorithm for cheapest or fastest routes, with case-insensitive station matching and typo suggestions.

## Run

Each activity reads its input from `Dataset/` and writes a corresponding output file in the project root:

```bash
python activity_1_1.py
python activity_1_2.py
python activity_1_3.py
python activity_1_4.py
```

Activity 1.4 prompts for departure and destination stations and supports cost- or time-optimized routes.

## Project structure

- `activity_1_*.py` — algorithm implementations
- `Dataset/` — input datasets for the four activities
- `activity_1_*_output.txt` — captured output artifacts

The original coursework document, archive, IDE files, and duplicate working copy are excluded from this public portfolio repository.

## Author

Redwan Ibney Hasan
