# 240. Search a 2D Matrix II — v1: Binary search in each row

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/search-a-2d-matrix-ii/)

## Problem

Each row of the `m × n` matrix is sorted left to right and each column top to bottom. Return `true` if `target` is in the matrix.

**Example**
```
[[1,4,7,11,15],[2,5,8,12,19],[3,6,9,16,22],[10,13,14,17,24],[18,21,23,26,30]]
target 5 → true,  target 20 → false
```

**Constraints**
* `1 <= m, n <= 300`

## Approach: Binary search in each row

> Every row is sorted, so search each one on its own.

**Row by row.** A row can be skipped if its first number is too large; then all following rows are too large as well. The sorted columns are used only for this end condition.

* Time: **O(m · log n)** — one binary search per row.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/search2_d_matrix_ii.hpp` | Solution |
| `tests/search2_d_matrix_ii_test.cpp` | Tests |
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

* [v2-staircase-from-the-top-right](../v2-staircase-from-the-top-right/README.md): Staircase from the top-right (`O(m + n)` time, `O(1)` space)
