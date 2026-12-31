# 889. Construct Binary Tree from Preorder and Postorder Traversal — v1: Search each time

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-postorder-traversal/)

## Problem

All values are different. Build a binary tree from its `preorder` and `postorder` traversal. If several trees are possible, any of them is accepted.

**Example**
```
[1,2,4,5,3,6,7], [4,5,2,6,7,3,1] → [1,2,3,4,5,6,7]
```

**Constraints**
* `1 <= n <= 30`

## Approach: Search each time

> Find the left child in the postorder with a loop.

**Copies of the ranges.** The same rule with copied ranges and a linear search. This is easier to read, but each level copies its values.

* Time: **O(n²)** — search and copies in every call, if the tree is a chain.
* Space: **O(n²)** — the copied arrays of all open calls, if the tree is a chain.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/tree_from_pre_post.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/tree_from_pre_post_test.cpp` | Tests |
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

* [v2-map-of-positions](../v2-map-of-positions/README.md): Map of positions (`O(n)` time, `O(n)` space)
