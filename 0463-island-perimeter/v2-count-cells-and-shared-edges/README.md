# 463. Island Perimeter — v2: Count cells and shared edges

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/island-perimeter/)

## Problem

A grid of `1` (land) and `0` (water) contains exactly one island with no lakes. Return the island's perimeter.

**Example**
```
0 1 0 0
1 1 1 0    → 16
0 1 0 0
1 1 0 0
```

**Constraints**
* `1 <= rows, cols <= 100`

## Approach: Count cells and shared edges

> Each land cell adds 4 edges; each pair of touching land cells hides 2 of them.

**Edges.** Every land cell has 4 sides. Each shared side between two land cells is counted once by each and is not part of the
perimeter. Count land cells and neighbours above and to the left: `4 · land - 2 · shared`.

* Time: **O(mn)** — each cell looks at a fixed number of neighbours.
* Space: **O(1)**.

## Project layout

| Path | Contents |
|------|----------|
| `src/island_perimeter.hpp` | Solution |
| `tests/island_perimeter_test.cpp` | Tests |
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

* [v1-look-at-all-four-sides](../v1-look-at-all-four-sides/README.md): Look at all four sides (`O(m · n)` time, `O(1)` space)
