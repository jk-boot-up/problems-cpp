# 1039. Minimum Score Triangulation of Polygon — v2: The triangle on each edge

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-score-triangulation-of-polygon/)

## Problem

A convex polygon has a value at each corner. Divide it into triangles; each one costs the product of its three corner values. Return the lowest total cost.

**Example**
```
[1,2,3]       → 6
[3,7,4,5]     → 144
[1,3,1,4,1,5] → 13
```

**Constraints**
* `3 <= n <= 50`

## Approach: The triangle on each edge

> The edge from i to j belongs to exactly one triangle; choose its third corner.

**Interval DP.** `cost[i][j]` is the lowest cost for the part of the polygon between the corners `i` and `j`. The triangle with the side `i–j` has a third corner `k` in between and leaves two smaller parts. Neighbouring corners cost nothing.

* Time: **O(n³)** — `n²` parts with up to `n` corners.
* Space: **O(n²)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/polygon_triangulation.hpp` | Solution |
| `tests/polygon_triangulation_test.cpp` | Tests |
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

* [v1-plain-recursion](../v1-plain-recursion/README.md): Plain recursion (`O(3^n)` time, `O(n)` space)
