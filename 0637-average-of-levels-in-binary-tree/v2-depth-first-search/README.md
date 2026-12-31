# 637. Average of Levels in Binary Tree — v2: Depth-first search

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/average-of-levels-in-binary-tree/)

## Problem

Return the average value of the nodes on each level of a binary tree, from top to bottom. Answers within `10^-5` are accepted.

**Example**
```
Input:  [3,9,20,null,null,15,7]
Output: [3.00000,14.50000,11.00000]
```

**Constraints**
* `1 <= n <= 10^4`; `-2^31 <= Node.val <= 2^31 - 1`

## Approach: Depth-first search

> Collect the sum and the count of each level.

**Depth as index.** The nodes of a level are visited at different times, so a sum and a counter are kept per level. The averages are computed at the end. `double` avoids an overflow of the sums.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion and one entry per level, up to `n`.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/average_of_levels.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/average_of_levels_test.cpp` | Tests |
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
