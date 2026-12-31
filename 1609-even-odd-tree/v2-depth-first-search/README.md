# 1609. Even Odd Tree — v2: Depth-first search

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/even-odd-tree/)

## Problem

A tree is **Even-Odd** if, with the root at level 0:

* on even levels, all values are **odd** and strictly increasing left to right;
* on odd levels, all values are **even** and strictly decreasing left to right.

Return whether the tree is Even-Odd.

**Example**
```
[1,10,4,3,null,7,9,12,8,6,null,null,2] → true
[5,4,2,3,3,7]                           → false
[5,9,1,3,5,7]                           → false
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Depth-first search

> Remember the last value of each level.

**One neighbour is enough.** The left side is visited first, so the nodes of each level come from left to right, although the levels alternate. A new node is compared with the last value of its level. A wrong node ends the search.

* Time: **O(n)** — one visit per node.
* Space: **O(h)** — recursion and one value per level, up to `n`.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/even_odd_tree.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/even_odd_tree_test.cpp` | Tests |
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

* [v1-level-order-checks](../v1-level-order-checks/README.md): Level-order checks (`O(n)` time, `O(w)` space)
