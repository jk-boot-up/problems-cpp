# 109. Convert Sorted List to Binary Search Tree — v3: In-order simulation

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/)

## Problem

Convert a sorted singly linked list into a height-balanced BST.

**Example**
```
-10 → -3 → 0 → 5 → 9  →  [0,-3,9,-10,null,5]  (one valid answer)
```

**Constraints**
* `0 <= n <= 2 * 10^4`

## Approach: In-order simulation

> Build the tree in in-order: recurse on the left half's size, then consume the list node as the root, then the right half.

**In-order construction.** Count the nodes. `build(lo, hi)` builds the left subtree from `lo..mid-1` first, which advances a shared list
pointer exactly to the middle value; create the root from it, advance, then build the right subtree. No random access is needed.

* Time: **O(n)** — each list node becomes one tree node.
* Space: **O(log n)** — the recursion depth of a balanced tree.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/sorted_list_to_bst.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `src/tree_node.hpp` | Binary tree node |
| `tests/sorted_list_to_bst_test.cpp` | Tests |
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

* [v1-find-the-middle-each-time](../v1-find-the-middle-each-time/README.md): Find the middle each time (`O(n log n)` time, `O(log n)` space)
* [v2-copy-the-values-first](../v2-copy-the-values-first/README.md): Copy the values first (`O(n)` time, `O(n)` space)
