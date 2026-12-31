# 958. Check Completeness of a Binary Tree — v1: Number the places

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-completeness-of-a-binary-tree/)

## Problem

In a complete binary tree, every level except possibly the last is full, and the last one is filled from the left. Return whether the tree is complete.

**Example**
```
[1,2,3,4,5,6]      → true
[1,2,3,4,5,null,7] → false
```

**Constraints**
* `1 <= number of nodes <= 100`

## Approach: Number the places

> Give each node its place number; in a complete tree, the largest equals the number of nodes.

**Numbers as in a heap.** The root is 1, the children of `i` are `2i` and `2i + 1`. A number above the node count shows that a place before it is empty. Stopping there also keeps the numbers small.

* Time: **O(n)** — each node at most once.
* Space: **O(h)** — recursion depth.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/complete_tree.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/complete_tree_test.cpp` | Tests |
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

* [v2-no-node-after-a-gap](../v2-no-node-after-a-gap/README.md): No node after a gap (`O(n)` time, `O(n)` space)
