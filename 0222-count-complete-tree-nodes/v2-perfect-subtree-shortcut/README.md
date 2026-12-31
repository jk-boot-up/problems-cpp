# 222. Count Complete Tree Nodes — v2: Perfect-subtree shortcut

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-complete-tree-nodes/)

## Problem

Count the nodes of a **complete** binary tree: every level is full except possibly the last, which is filled from the left.

**Example 1**
```
Input:  [1,2,3,4,5,6]
Output: 6
```

**Example 2**
```
Input:  []
Output: 0
```

**Constraints**
* `0 <= n <= 5 * 10^4`; the tree is complete.

**Follow-up:** faster than O(n).

## Approach: Perfect-subtree shortcut

> If the leftmost and rightmost depths match, the subtree is perfect (2^h − 1 nodes); otherwise recurse.

**Compare edge heights.** Walk down the left edge and the right edge. If both heights are `h`, the subtree is perfect and has
`2^h - 1` nodes. Otherwise count `1 + count(left) + count(right)`; one of the two halves is always perfect, so only one branch goes deep.

* Time: **O(log² n)** — O(log n) levels of recursion, each measuring heights in O(log n).
* Space: **O(log n)** — the recursion depth.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/count_complete_tree_nodes.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/count_complete_tree_nodes_test.cpp` | Tests |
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

* [v1-count-every-node](../v1-count-every-node/README.md): Count every node (`O(n)` time, `O(log n)` space)
