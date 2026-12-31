# 934. Shortest Bridge — v2: DFS one island, BFS outward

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

## Approach: DFS one island, BFS outward

> Mark one island with a flood fill, then expand it one ring of water at a time until it touches the other.

**Grow the island.** Find any land cell and flood its island, recoloring it to 2 and queueing every cell. Then run a BFS from all of them together: each
level steps onto one more ring of water. The first time a step reaches a `1`, the number of completed rings is the bridge length.

* Time: **O(n²)** — each cell is queued at most once.
* Space: **O(n²)** — the queue.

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

* [v1-compare-all-pairs-of-land-cells](../v1-compare-all-pairs-of-land-cells/README.md): Compare all pairs of land cells (`O(n^4)` time, `O(n²)` space)
