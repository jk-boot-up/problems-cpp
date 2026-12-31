# 1411. Number of Ways to Paint N × 3 Grid — v2: Matrix power

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-ways-to-paint-n-3-grid/)

## Problem

Paint an `n × 3` grid with three colors so that neighbouring cells differ, horizontally and vertically. Return the number of ways modulo `10^9 + 7`.

**Example**
```
n = 1    → 12
n = 5000 → 30228214
```

**Constraints**
* `1 <= n <= 5000`

## Approach: Matrix power

> Rows have only two kinds of patterns, and the step to the next row is always the same matrix.

**Two kinds of rows.** ABA uses two colors, ABC all three; there are 6 rows of each kind. Below an ABA row fit 3 of kind ABA and 2 of kind ABC; below an ABC row fit 2 and 2. With the matrix `[[3,2],[2,2]]`, the counts after `n` rows are its power `n - 1` times `(6, 6)`. Repeated squaring computes the power in few steps.

* Time: **O(log n)** — one squaring per bit of `n`.
* Space: **O(1)** — 2 × 2 matrices.

## Project layout

| Path | Contents |
|------|----------|
| `src/paint_grid.hpp` | Solution |
| `tests/paint_grid_test.cpp` | Tests |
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

* [v1-row-by-row](../v1-row-by-row/README.md): Row by row (`O(n)` time, `O(1)` space)
