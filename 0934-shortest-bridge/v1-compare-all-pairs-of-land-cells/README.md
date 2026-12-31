# 934. Shortest Bridge — v1: Compare all pairs of land cells

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-bridge/)

## Problem

An `n x n` grid contains exactly two islands of `1`s (4-directional). Return the smallest number of `0`s that must be flipped to join them.

**Example**
```
[[0,1],[1,0]]             → 1
[[0,1,0],[0,0,0],[0,0,1]] → 2
[[1,1,1,1,1],[1,0,0,0,1],[1,0,1,0,1],[1,0,0,0,1],[1,1,1,1,1]] → 1
```

**Constraints**
* `2 <= n <= 100`

## Approach: Compare all pairs of land cells

> List the cells of both islands; the bridge between two cells needs |Δrow| + |Δcol| − 1 flips.

**Brute force.** Flood fill splits the land into two lists. A straight (Manhattan) path between a cell of each needs `distance - 1` flips; take the minimum
over all pairs.

* Time: **O(n^4)** — both islands can hold about n² / 2 cells.
* Space: **O(n²)** — the two lists.

## Project layout

| Path | Contents |
|------|----------|
| `src/shortest_bridge.hpp` | Solution |
| `tests/shortest_bridge_test.cpp` | Tests |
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

* [v2-dfs-one-island-bfs-outward](../v2-dfs-one-island-bfs-outward/README.md): DFS one island, BFS outward (`O(n²)` time, `O(n²)` space)
