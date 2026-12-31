# 1161. Maximum Level Sum of a Binary Tree — v2: Depth-first search

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-level-sum-of-a-binary-tree/)

## Problem

The root is level 1, its children level 2, and so on. Return the smallest level whose node values have the maximal sum.

**Example**
```
[1,7,0,7,-8,null,null] → 2,   [989,null,10250,98693,-89388,null,null,null,-32127] → 2
```

**Constraints**
* `1 <= n <= 10^4`

## Approach: Depth-first search

> Add each node to the sum of its level and compare all sums at the end.

**Sums per level.** Levels grow at different times, so the comparison must wait until all nodes were visited. Only a larger sum replaces the best one, so the first level wins if sums are equal.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion and one sum per level, up to `n`.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_level_sum.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/maximum_level_sum_test.cpp` | Tests |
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

* [v1-level-order-bfs](../v1-level-order-bfs/README.md): Level-order BFS (`O(n)` time, `O(w)` space)
