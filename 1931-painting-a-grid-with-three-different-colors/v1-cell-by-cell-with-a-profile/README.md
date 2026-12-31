# 1931. Painting a Grid With Three Different Colors — v1: Cell by cell with a profile

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/painting-a-grid-with-three-different-colors/)

## Problem

Colour every cell of an `m × n` grid red, green or blue so that neighbouring cells differ. Return the number of ways modulo `10^9 + 7`.

**Example**
```
m = 1, n = 1 → 3
m = 1, n = 2 → 6
m = 5, n = 5 → 580986
```

**Constraints**
* `1 <= m <= 5`, `1 <= n <= 1000`

## Approach: Cell by cell with a profile

> Fill the grid in reading order and remember only the last m colours.

**Broken profile.** Going down each column, a new cell must differ from the cell above (the last colour) and from the one to its left (the colour `m` cells ago). A map from the last `m` colours to the number of ways is enough.

* Time: **O(m · n · 3^m)** — up to three extensions for each profile and cell.
* Space: **O(3^m)** — the profiles.

## Project layout

| Path | Contents |
|------|----------|
| `src/paint_grid_three_colors.hpp` | Solution |
| `tests/paint_grid_three_colors_test.cpp` | Tests |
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

* [v2-one-column-at-a-time](../v2-one-column-at-a-time/README.md): One column at a time (`O(n · C²)` time, `O(C²)` space)
