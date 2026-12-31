# 701. Insert into a Binary Search Tree — v1: Recursion

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/insert-into-a-binary-search-tree/)

## Problem

Insert `val` (not already present) into a BST and return the root. Any valid BST is accepted.

**Example**
```
root = [4,2,7,1,3], val = 5 → [4,2,7,1,3,5]
```

**Constraints**
* `0 <= n <= 10^4`

## Approach: Recursion

> Insert into the correct subtree and hang the result back.

**Short form.** An empty place becomes the new node. Otherwise, the call replaces the child by the result of the insertion, which is the same node in most cases.

* Time: **O(h)** — one way down; up to `n` for a chain.
* Space: **O(h)** — recursion depth.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/insert_into_bst.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/insert_into_bst_test.cpp` | Tests |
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

* [v2-iterative-descent](../v2-iterative-descent/README.md): Iterative descent (`O(h)` time, `O(1)` space)
