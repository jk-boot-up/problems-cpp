# 1039. Minimum Score Triangulation of Polygon — v1: Plain recursion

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

## Approach: Plain recursion

> Try each third corner and solve both remaining parts again and again.

**The same recursion without a table.** Equal parts are solved many times; only good for understanding the idea.

* Time: **O(3^n)** — every part is recomputed for each surrounding part.
* Space: **O(n)** — recursion depth.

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

* [v2-the-triangle-on-each-edge](../v2-the-triangle-on-each-edge/README.md): The triangle on each edge (`O(n³)` time, `O(n²)` space)
