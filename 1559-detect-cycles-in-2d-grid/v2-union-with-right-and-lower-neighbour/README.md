# 1559. Detect Cycles in 2D Grid — v2: Union with right and lower neighbour

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/detect-cycles-in-2d-grid/)

## Problem

Return whether the grid contains a cycle of cells with the same letter: at least 4 cells, moving in four directions, without going straight back to the previous cell.

**Example**
```
[[a,a,a,a],[a,b,b,a],[a,b,b,a],[a,a,a,a]] → true
[[a,b,b],[b,z,b],[b,b,a]]                 → false
```

**Constraints**
* `1 <= m, n <= 500`

## Approach: Union with right and lower neighbour

> An edge between two cells that are already connected closes a cycle.

**Each edge once.** Connect every cell with its right and its lower neighbour if the letters are equal. If both already belong to the same group, there are now two different ways between them: a cycle. Cycles in a grid automatically have at least 4 cells.

* Time: **O(m · n)** — practically; two unions per cell with path halving.
* Space: **O(m · n)** — the parent array.

## Project layout

| Path | Contents |
|------|----------|
| `src/cycles_in_grid.hpp` | Solution |
| `tests/cycles_in_grid_test.cpp` | Tests |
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

* [v1-depth-first-search-with-the-previous-cell](../v1-depth-first-search-with-the-previous-cell/README.md): Depth-first search with the previous cell (`O(m · n)` time, `O(m · n)` space)
