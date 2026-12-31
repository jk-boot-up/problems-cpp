# 515. Find Largest Value in Each Tree Row — v2: Depth-first search

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-largest-value-in-each-tree-row/)

## Problem

Return the largest value in each row of a binary tree, from top to bottom.

**Example**
```
[1,3,2,5,3,null,9] → [1,3,9]
[1,2,3]            → [1,3]
```

**Constraints**
* `0 <= n <= 10^4`

## Approach: Depth-first search

> Visit the tree in depth and update the maximum of the current row.

**Depth as index.** The first node of a row adds an entry, every further node can only increase it. The order of the visits does not matter for a maximum.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion depth, up to `n`, besides the result.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/largest_value_per_row.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/largest_value_per_row_test.cpp` | Tests |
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

* [v1-bfs-with-a-level-maximum](../v1-bfs-with-a-level-maximum/README.md): BFS with a level maximum (`O(n)` time, `O(w)` space)
