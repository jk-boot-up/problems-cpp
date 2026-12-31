# 102. Binary Tree Level Order Traversal — v2: Queue, level by level

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-level-order-traversal/)

## Problem

Return the level-order traversal of a binary tree's values: left to right, level by level, as a list of lists.

**Example**
```
Input:  [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]
```

**Constraints**
* `0 <= n <= 2000`

## Approach: Queue, level by level

> A queue visits nodes in level order; cut it into levels by processing exactly the current queue size each round.

**BFS.** Each round, remember `size = queue.size()`; pop exactly `size` nodes into one list and enqueue their children.

* Time: **O(n)** — each node is enqueued once.
* Space: **O(w)** — the widest level (plus the output).

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/level_order_traversal.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/level_order_traversal_test.cpp` | Tests |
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

* [v1-recursion-with-depth](../v1-recursion-with-depth/README.md): Recursion with depth (`O(n)` time, `O(h)` space)
