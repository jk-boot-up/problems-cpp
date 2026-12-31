# 1791. Find Center of Star Graph — v2: Compare two edges

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Graph &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-center-of-star-graph/)

## Problem

An undirected **star** graph has one centre connected to every other node, and no other edges. Given its edges, return the centre.

**Example**
```
[[1,2],[2,3],[4,2]]       → 2
[[1,2],[5,1],[1,3],[1,4]] → 1
```

**Constraints**
* `3 <= n <= 10^5`; the input is a valid star

## Approach: Compare two edges

> The centre is in every edge, so it is the endpoint the first two edges share.

**Shared endpoint.** Every edge touches the centre and no other node appears twice, so the node common to `edges[0]` and `edges[1]` is the
centre.

* Time: **O(1)** — only two edges are read.
* Space: **O(1)**.

## Project layout

| Path | Contents |
|------|----------|
| `src/find_center_of_star.hpp` | Solution |
| `tests/find_center_of_star_test.cpp` | Tests |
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

* [v1-count-the-edges-of-each-node](../v1-count-the-edges-of-each-node/README.md): Count the edges of each node (`O(n)` time, `O(n)` space)
