# 304. Range Sum Query 2D - Immutable — v2: Prefix sums per row

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/range-sum-query-2d-immutable/)

## Problem

Implement `NumMatrix`:

* `NumMatrix(vector<vector<int>> matrix)`
* `int sumRegion(int row1, int col1, int row2, int col2)` — the sum of the rectangle with corners `(row1, col1)` and `(row2, col2)`,
  inclusive, in O(1).

**Example**
```
matrix = [[3,0,1,4,2],[5,6,3,2,1],[1,2,0,1,5],[4,1,0,1,7],[1,0,3,0,5]]
sumRegion(2,1,4,3) → 8, sumRegion(1,1,2,2) → 11, sumRegion(1,2,2,4) → 12
```

**Constraints**
* `1 <= m, n <= 200`, up to `10^4` queries

## Approach: Prefix sums per row

> Every row of the region is a difference of two values.

**One dimension prepared.** `sums[r][c]` is the sum of the first `c` numbers in row `r`. A region with `h` rows needs `h` subtractions.

* Time: **O(m)** — for `sumRegion`; the preparation takes O(m · n).
* Space: **O(m · n)** — the sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/num_matrix.hpp` | Solution |
| `tests/num_matrix_test.cpp` | Tests |
| `tests/check.hpp` | Small test framework, no installation needed |
| `animation/index.html` | Animated walkthrough with spoken narration |
| `HOW_TO_RUN.md`, `.html`, `.pdf` | How to run this project, step by step |

## Build and test

Step-by-step guide: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).

This folder is a standalone project. It needs only a compiler with C++20 support (GCC 11, Clang 14 or newer).

```bash
make            # builds and runs the tests
make sanitize   # the same with the address and undefined behaviour sanitizers
```

Or with CMake:

```bash
cmake -B build && cmake --build build && ctest --test-dir build --output-on-failure
```

## Animation

Open [`animation/index.html`](animation/index.html) in a browser. It has three tabs:

* **Problem:** the statement and the key idea.
* **Walkthrough:** pick a scenario and press **Play**. Each step is animated and read aloud by your browser's speech
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v1-add-the-cells-directly](../v1-add-the-cells-directly/README.md): Add the cells directly (`O(m · n)` time, `O(1)` space)
* [v3-2-d-prefix-sums](../v3-2-d-prefix-sums/README.md): 2-D prefix sums (`O(1)` time, `O(mn)` space)
