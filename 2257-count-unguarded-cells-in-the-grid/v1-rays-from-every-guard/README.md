# 2257. Count Unguarded Cells in the Grid — v1: Rays from every guard

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-unguarded-cells-in-the-grid/)

## Problem

In an `m × n` grid, guards see in all four directions until a wall or another guard blocks the view. Return how many empty cells no guard can see.

**Example**
```
m = 4, n = 6, guards = [[0,0],[1,1],[2,3]], walls = [[0,1],[2,2],[1,4]] → 7
m = 3, n = 3, guards = [[1,1]], walls = [[0,1],[1,0],[2,1],[1,2]]       → 4
```

**Constraints**
* `2 <= m * n <= 10^5`

## Approach: Rays from every guard

> Mark the cells each guard sees until something blocks the view.

**Simulation.** Walk from each guard in four directions and stop at walls and guards. A cell can be crossed by at most two guards per axis, since guards block each other, so this is linear as well.

* Time: **O(m · n)** — each cell is crossed at most four times.
* Space: **O(m · n)** — the grid.

## Project layout

| Path | Contents |
|------|----------|
| `src/count_unguarded.hpp` | Solution |
| `tests/count_unguarded_test.cpp` | Tests |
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

* [v2-sweep-rows-and-columns](../v2-sweep-rows-and-columns/README.md): Sweep rows and columns (`O(m · n)` time, `O(m · n)` space)
