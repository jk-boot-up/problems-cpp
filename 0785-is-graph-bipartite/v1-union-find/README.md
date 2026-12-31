# 785. Is Graph Bipartite? — v1: Union-find

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/is-graph-bipartite/)

## Problem

`graph[u]` lists the neighbours of node `u` in an undirected graph (possibly disconnected). Return `true` if the nodes can be split into two
sets so that every edge joins nodes from different sets.

**Example**
```
[[1,2,3],[0,2],[0,1,3],[0,2]] → false
[[1,3],[0,2],[1,3],[0,2]]     → true
```

**Constraints**
* `1 <= n <= 100`

## Approach: Union-find

> All neighbours of a node must be on the same side.

**Join the opposite side.** For each node, join all its neighbours into one group. If a node is in the same group as one of its neighbours, both would need the same color, which is impossible. No colors need to be stored.

* Time: **O(V + E)** — nearly constant work per edge, thanks to path shortening.
* Space: **O(V)** — one parent per node.

## Project layout

| Path | Contents |
|------|----------|
| `src/is_graph_bipartite.hpp` | Solution |
| `tests/is_graph_bipartite_test.cpp` | Tests |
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

* [v2-bfs-two-colouring](../v2-bfs-two-colouring/README.md): BFS two-colouring (`O(V + E)` time, `O(V)` space)
