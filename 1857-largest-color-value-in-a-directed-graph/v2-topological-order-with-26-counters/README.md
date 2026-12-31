# 1857. Largest Color Value in a Directed Graph — v2: Topological order with 26 counters

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-color-value-in-a-directed-graph/)

## Problem

Each node of a directed graph has a color (a letter). The value of a path is the count of its most frequent color. Return the largest value of any path, or `-1` if the graph contains a cycle.

**Example**
```
"abaca", [[0,1],[0,2],[2,3],[3,4]] → 3   (0 → 2 → 3 → 4 has three a)
"a", [[0,0]]                       → -1
```

**Constraints**
* up to `10^5` nodes and edges

## Approach: Topological order with 26 counters

> For each node and color, keep the largest count on any path that ends there.

**Kahn's algorithm with DP.** Process a node only when all its predecessors are done. Then its counters are final: add its own color and pass the maximum of each color to all successors. If not all nodes are processed, there is a cycle.

* Time: **O(26 · (n + m))** — 26 counters per edge.
* Space: **O(26 · n + m)** — counters and adjacency lists.

## Project layout

| Path | Contents |
|------|----------|
| `src/largest_color_value.hpp` | Solution |
| `tests/largest_color_value_test.cpp` | Tests |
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

* [v1-depth-first-search-with-memory](../v1-depth-first-search-with-memory/README.md): Depth-first search with memory (`O(26 · (n + m))` time, `O(26 · n + m)` space)
