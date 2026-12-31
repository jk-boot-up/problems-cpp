# 1368. Minimum Cost to Make at Least One Valid Path in a Grid — v1: Dijkstra with a heap

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/)

## Problem

Each cell has an arrow: 1 right, 2 left, 3 down, 4 up. Changing the arrow of a cell costs 1. Return the smallest cost so that following the arrows from the top-left cell leads to the bottom-right one.

**Example**
```
[[1,1,1,1],[2,2,2,2],[1,1,1,1],[2,2,2,2]] → 3
[[1,1,3],[3,2,2],[1,1,4]]                 → 0
[[1,2],[4,3]]                             → 1
```

**Constraints**
* `1 <= m, n <= 100`

## Approach: Dijkstra with a heap

> Use the general shortest path algorithm.

**Priority queue.** Take the cell with the smallest cost each time. This works for any weights, but every heap operation costs a logarithm.

* Time: **O(m · n · log(m · n))** — heap operations for up to 4 edges per cell.
* Space: **O(m · n)** — costs and heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/min_cost_valid_path.hpp` | Solution |
| `tests/min_cost_valid_path_test.cpp` | Tests |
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

* [v2-0-1-breadth-first-search](../v2-0-1-breadth-first-search/README.md): 0-1 breadth-first search (`O(m · n)` time, `O(m · n)` space)
