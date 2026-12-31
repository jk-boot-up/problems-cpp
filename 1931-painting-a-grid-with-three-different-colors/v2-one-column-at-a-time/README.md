# 1931. Painting a Grid With Three Different Colors — v2: One column at a time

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

## Approach: One column at a time

> Only the colours of the previous column matter; there are at most 48 valid columns.

**Column states.** Write a column as a number with `m` digits in base 3 and keep those without equal neighbours: `3 · 2^(m-1)`. Find once which pairs of columns differ in every row. `ways[s]` counts the grids that end with column `s`; the next column adds up all compatible states.

* Time: **O(n · C²)** — `C` is the number of valid columns, at most 48.
* Space: **O(C²)** — the compatible pairs.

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

* [v1-cell-by-cell-with-a-profile](../v1-cell-by-cell-with-a-profile/README.md): Cell by cell with a profile (`O(m · n · 3^m)` time, `O(3^m)` space)
