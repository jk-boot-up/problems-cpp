# 2812. Find the Safest Path in a Grid — v2: Distance map and widest path

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-safest-path-in-a-grid/)

## Problem

In an `n x n` grid, 1 marks a thief. The safeness of a path from the top-left to the bottom-right is the smallest Manhattan distance from any of its cells to any thief. Return the largest possible safeness.

**Example**
```
[[1,0,0],[0,0,0],[0,0,1]]                     → 0
[[0,0,1],[0,0,0],[0,0,0]]                     → 2
[[0,0,0,1],[0,0,0,0],[0,0,0,0],[1,0,0,0]]     → 2
```

**Constraints**
* `1 <= n <= 400`, at least one thief

## Approach: Distance map and widest path

> First find each cell's distance to a thief, then always walk on through the safest cell available.

**Two searches.** A BFS from all thieves together gives the distance of every cell. Then a max-heap version of Dijkstra maximizes the smallest value on the way: take the cell with the best safeness so far, and give each neighbour the minimum of that and its own distance.

* Time: **O(n² log n)** — the BFS is O(n²), the heap adds the logarithm.
* Space: **O(n²)** — distances and heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/safest_path_in_grid.hpp` | Solution |
| `tests/safest_path_in_grid_test.cpp` | Tests |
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

* [v1-lower-the-limit-step-by-step](../v1-lower-the-limit-step-by-step/README.md): Lower the limit step by step (`O(n³)` time, `O(n²)` space)
