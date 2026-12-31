# 84. Largest Rectangle in Histogram — v1: Extend from each bar

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-rectangle-in-histogram/)

## Problem

Bars of width 1 have heights `heights[i]`. Return the area of the largest rectangle that fits inside the histogram.

**Example**
```
[2,1,5,6,2,3] → 10   (heights 5 and 6, width 2)
[2,4]         → 4
```

**Constraints**
* `1 <= heights.length <= 10^5`; `0 <= heights[i] <= 10^4`

## Approach: Extend from each bar

> For every left end, go right and keep the lowest bar.

**Brute force.** A rectangle from `left` to `right` is as high as the lowest bar in between. For a fixed left end, the lowest bar is updated in one step.

* Time: **O(n²)** — all pairs of ends.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/largest_rectangle_histogram.hpp` | Solution |
| `tests/largest_rectangle_histogram_test.cpp` | Tests |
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

* [v2-monotonic-stack](../v2-monotonic-stack/README.md): Monotonic stack (`O(n)` time, `O(n)` space)
