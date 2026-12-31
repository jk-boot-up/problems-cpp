# 1260. Shift 2D Grid — v1: Shift step by step

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shift-2d-grid/)

## Problem

One shift moves every element one place right in row-major order, with the last element wrapping to the top-left. Return the grid after `k`
shifts.

**Example**
```
grid = [[1,2,3],[4,5,6],[7,8,9]], k = 1 → [[9,1,2],[3,4,5],[6,7,8]]
```

**Constraints**
* `1 <= m, n <= 50`; `0 <= k <= 100`

## Approach: Shift step by step

> Move all numbers by one place and repeat this k times.

**Direct simulation.** Carry one number along: put it into the next cell and take the old number from there. The number of the last cell begins the next round at the first cell.

* Time: **O(k · m · n)** — one pass per shift.
* Space: **O(1)** — in place, besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/shift2_d_grid.hpp` | Solution |
| `tests/shift2_d_grid_test.cpp` | Tests |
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

* [v2-flat-index-rotation](../v2-flat-index-rotation/README.md): Flat index rotation (`O(m·n)` time, `O(m·n)` space)
