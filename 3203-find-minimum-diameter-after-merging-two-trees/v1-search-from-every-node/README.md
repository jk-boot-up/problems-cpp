# 3203. Find Minimum Diameter After Merging Two Trees — v1: Search from every node

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-minimum-diameter-after-merging-two-trees/)

## Problem

Two trees are given by their edges. Connect one node of the first with one node of the second by a new edge. Return the smallest possible diameter (longest path, in edges) of the result.

**Example**
```
edges1 = [[0,1],[0,2],[0,3]], edges2 = [[0,1]] → 3
```

**Constraints**
* up to `10^5` nodes each

## Approach: Search from every node

> Compute the largest distance from every node; the minimum belongs to the center, the maximum is the diameter.

**Radius and diameter.** The best node to connect is the one whose largest distance is smallest. The result is the maximum of both diameters and `radius1 + 1 + radius2`.

* Time: **O(n² + m²)** — a search from every node.
* Space: **O(n + m)** — adjacency lists and queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/merge_trees_diameter.hpp` | Solution |
| `tests/merge_trees_diameter_test.cpp` | Tests |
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

* [v2-two-searches-per-tree](../v2-two-searches-per-tree/README.md): Two searches per tree (`O(n + m)` time, `O(n + m)` space)
