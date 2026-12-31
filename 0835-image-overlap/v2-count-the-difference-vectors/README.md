# 835. Image Overlap — v2: Count the difference vectors

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/image-overlap/)

## Problem

Two binary images have the size `n × n`. Move one of them by any number of cells in both directions, without rotating it; ones that leave the image disappear. Return the largest number of places where both images have a 1.

**Example**
```
[[1,1,0],[0,1,0],[0,1,0]], [[0,0,0],[0,1,1],[0,0,1]] → 3
[[0]], [[0]] → 0
```

**Constraints**
* `1 <= n <= 30`

## Approach: Count the difference vectors

> Each pair of ones asks for one translation; count which one is asked for most.

**Pairs of ones.** To put the 1 at `p` onto the 1 at `q`, the image must move by `q - p`. All pairs with the same vector fit at the same time. This is fast if there are only a few ones.

* Time: **O(n² + k₁ · k₂)** — `k₁` and `k₂` ones; O(n⁴) if the images are full.
* Space: **O(n²)** — the lists of ones and the counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/image_overlap.hpp` | Solution |
| `tests/image_overlap_test.cpp` | Tests |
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

* [v1-move-cell-by-cell](../v1-move-cell-by-cell/README.md): Move cell by cell (`O(n⁴)` time, `O(1)` space)
* [v3-rows-as-bitmasks](../v3-rows-as-bitmasks/README.md): Rows as bitmasks (`O(n³)` time, `O(n)` space)
