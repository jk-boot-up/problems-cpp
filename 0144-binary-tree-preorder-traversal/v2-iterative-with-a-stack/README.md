# 144. Binary Tree Preorder Traversal — v2: Iterative with a stack

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-preorder-traversal/)

## Problem

Return the **preorder** traversal (node, left, right) of a binary tree's values.

**Example**
```
[1,null,2,3] → [1,2,3]
```

**Constraints**
* `0 <= n <= 100`

## Approach: Iterative with a stack

> Visit a node, then its left subtree, then its right; with a stack, push the right child first so the left pops first.

**Stack.** Pop a node, record it, push its right child then its left child.

* Time: **O(n)** — each node once.
* Space: **O(h)** — the stack.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/preorder_traversal.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/preorder_traversal_test.cpp` | Tests |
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

* [v1-recursion](../v1-recursion/README.md): Recursion (`O(n)` time, `O(h)` space)
* [v3-morris-traversal](../v3-morris-traversal/README.md): Morris traversal (`O(n)` time, `O(1)` space)
