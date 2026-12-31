# 980. Unique Paths III — v2: Walk and count the free cells

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-paths-iii/)

## Problem

In the grid, 1 is the start, 2 the end, 0 a free cell and -1 an obstacle. Return the number of paths from start to end (moving in four directions) that visit every cell without an obstacle exactly once.

**Example**
```
[[1,0,0,0],[0,0,0,0],[0,0,2,-1]] → 2
[[1,0,0,0],[0,0,0,0],[0,0,0,2]]  → 4
[[0,1],[2,0]]                    → 0
```

**Constraints**
* at most `20` cells

## Approach: Walk and count the free cells

> Mark cells while walking; a path counts if the end is reached when no free cell is left.

**Backtracking.** Block a cell when entering it and free it when leaving. `left` is the number of steps still needed to visit everything. At the end cell, the path is complete exactly if `left` is 0.

* Time: **O(3^(m · n))** — at most three ways on from each cell.
* Space: **O(m · n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/unique_paths_three.hpp` | Solution |
| `tests/unique_paths_three_test.cpp` | Tests |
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

* [v1-memoize-visited-sets](../v1-memoize-visited-sets/README.md): Memoize visited sets (`O(4 · N · 2^N)` time, `O(N · 2^N)` space)
