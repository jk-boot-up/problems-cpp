# 1557. Minimum Number of Vertices to Reach All Nodes — v2: Vertices without incoming edges

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-vertices-to-reach-all-nodes/)

## Problem

In a directed graph without cycles, return the smallest set of vertices from which all vertices can be reached, in any order.

**Example**
```
n = 6, [[0,1],[0,2],[2,5],[3,4],[4,2]] → [0,3]
n = 5, [[0,1],[2,1],[3,1],[1,4],[2,4]] → [0,2,3]
```

**Constraints**
* up to `10^5` vertices and edges

## Approach: Vertices without incoming edges

> A vertex with an incoming edge can be reached from others; one without must be chosen.

**Go backwards.** From any vertex, follow incoming edges backwards. Without cycles, this ends at a vertex without incoming edges, so these vertices are enough. Each of them is also necessary, because nobody else reaches it.

* Time: **O(n + m)** — one pass over the edges, one over the vertices.
* Space: **O(n)** — a mark per vertex.

## Project layout

| Path | Contents |
|------|----------|
| `src/vertices_to_reach_all.hpp` | Solution |
| `tests/vertices_to_reach_all_test.cpp` | Tests |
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

* [v1-search-an-incoming-edge](../v1-search-an-incoming-edge/README.md): Search an incoming edge (`O(n · m)` time, `O(1)` space)
