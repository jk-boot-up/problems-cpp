# 2608. Shortest Cycle in a Graph — v2: Breadth-first search from each vertex

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-cycle-in-a-graph/)

## Problem

Return the length of the shortest cycle in an undirected graph, or `-1` if there is none.

**Example**
```
n = 7, [[0,1],[1,2],[2,0],[3,4],[4,5],[5,6],[6,3]] → 3
n = 4, [[0,1],[0,2]]                               → -1
```

**Constraints**
* up to `1000` vertices and edges

## Approach: Breadth-first search from each vertex

> When the search meets an already visited vertex on another way, it has found a cycle.

**Two ways meet.** During a search from `s`, let `u` see a visited vertex `v` that is not its parent. Then both ways from `s` together with this edge have the length `dist[u] + dist[v] + 1`. This is never shorter than a real cycle, and for a start on the shortest cycle, it is exactly its length.

* Time: **O(n · (n + m))** — one search per vertex.
* Space: **O(n + m)** — lists, distances and queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/shortest_cycle.hpp` | Solution |
| `tests/shortest_cycle_test.cpp` | Tests |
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

* [v1-leave-out-each-edge](../v1-leave-out-each-edge/README.md): Leave out each edge (`O(m · (n + m))` time, `O(n + m)` space)
