# 2265. Count Nodes Equal to Average of Subtree — v2: Sum and size from below

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-nodes-equal-to-average-of-subtree/)

## Problem

Return how many nodes have a value equal to the average of all values in their subtree (rounded down, the node included).

**Example**
```
[4,8,5,0,1,null,6] → 5
[1]                → 1
```

**Constraints**
* `1 <= number of nodes <= 1000`

## Approach: Sum and size from below

> Each call returns the sum and the number of nodes of its subtree.

**Post-order.** Both children first; then sum and size of the subtree follow by adding. Integer division rounds down.

* Time: **O(n)** — each node once.
* Space: **O(h)** — recursion depth; O(n) for a chain.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/average_of_subtree.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/average_of_subtree_test.cpp` | Tests |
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

* [v1-compute-each-subtree-anew](../v1-compute-each-subtree-anew/README.md): Compute each subtree anew (`O(n · h)` time, `O(h)` space)
