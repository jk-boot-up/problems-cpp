# 1266. Minimum Time Visiting All Points — v2: Larger of the two distances

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-time-visiting-all-points/)

## Problem

In one second you can move one unit horizontally, vertically or diagonally. Return the time to visit all points in the given order.

**Example**
```
[[1,1],[3,4],[-1,0]] → 7
[[3,2],[-2,2]]       → 5
```

**Constraints**
* `1 <= n <= 100`

## Approach: Larger of the two distances

> Diagonal steps cover both directions at once, so only the larger difference counts.

**Chebyshev distance.** Between two points, go diagonally until one coordinate fits, then straight. This takes `max(|dx|, |dy|)` seconds. Add this up for all neighbours in the list.

* Time: **O(n)** — one calculation per pair of neighbours.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/visit_all_points.hpp` | Solution |
| `tests/visit_all_points_test.cpp` | Tests |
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

* [v1-walk-step-by-step](../v1-walk-step-by-step/README.md): Walk step by step (`O(n · d)` time, `O(1)` space)
