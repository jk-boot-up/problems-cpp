# 889. Construct Binary Tree from Preorder and Postorder Traversal — v2: Map of positions

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-postorder-traversal/)

## Problem

All values are different. Build a binary tree from its `preorder` and `postorder` traversal. If several trees are possible, any of them is accepted.

**Example**
```
[1,2,4,5,3,6,7], [4,5,2,6,7,3,1] → [1,2,3,4,5,6,7]
```

**Constraints**
* `1 <= n <= 30`

## Approach: Map of positions

> The value after the root in the preorder is the root of the left subtree; its place in the postorder gives the size.

**Sizes from the postorder.** The first value of a range is the root. The next one is the root of the left subtree. In the postorder, the left subtree ends exactly at this value, which gives its size. If a node has only one child, both sides are possible; here it always becomes the left one. A table stores the position of each value.

* Time: **O(n)** — constant work per node.
* Space: **O(n)** — the table and the recursion.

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

* [v1-search-each-time](../v1-search-each-time/README.md): Search each time (`O(n²)` time, `O(n²)` space)
