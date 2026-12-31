# 1091. Shortest Path in Binary Matrix — v2: Prefer cells near the goal

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-path-in-binary-matrix/)

## Problem

In an `n × n` grid of `0` (open) and `1` (blocked), return the number of cells on the shortest path from the top-left to the
bottom-right moving in any of the 8 directions through open cells, or `-1`.

**Example**
```
[[0,1],[1,0]]                 → 2
[[0,0,0],[1,1,0],[1,1,0]]     → 4
[[1,0,0],[1,1,0],[1,1,0]]     → -1
```

**Constraints**
* `1 <= n <= 100`

## Approach: Prefer cells near the goal

> A* search visits first where the shortest total way is still possible.

**Estimate the rest.** From `(r, c)`, at least `max(n-1-r, n-1-c)` more steps are needed. The heap is ordered by the length so far plus this estimate. Since the estimate is never too large, the first arrival at the goal is optimal. In open areas, far fewer cells are visited than with a plain search.

* Time: **O(n² log n)** — each cell can enter the heap; often much less.
* Space: **O(n²)** — distances and heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/shortest_path_binary_matrix.hpp` | Solution |
| `tests/shortest_path_binary_matrix_test.cpp` | Tests |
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

* [v1-8-direction-bfs](../v1-8-direction-bfs/README.md): 8-direction BFS (`O(n²)` time, `O(n²)` space)
