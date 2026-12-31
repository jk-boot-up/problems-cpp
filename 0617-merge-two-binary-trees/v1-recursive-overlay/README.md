# 617. Merge Two Binary Trees — v1: Recursive overlay

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/merge-two-binary-trees/)

## Problem

Merge two binary trees: overlapping nodes sum their values; a node present in only one tree is used as is. Return the merged tree.

**Example**
```
root1 = [1,3,2,5], root2 = [2,1,3,null,4,null,7] → [3,4,5,5,4,null,7]
```

**Constraints**
* `0 <= nodes <= 2000`

## Approach: Recursive overlay

> Overlay the trees: where both have a node, add the values; otherwise take whichever node exists.

**Recursion.** If either side is null return the other; otherwise add the values into `t1` and merge the children pairwise.

* Time: **O(min(n, m))** — only overlapping nodes are visited.
* Space: **O(h)** — the recursion stack.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/merge_two_binary_trees.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/merge_two_binary_trees_test.cpp` | Tests |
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

* [v2-stack-of-pairs](../v2-stack-of-pairs/README.md): Stack of pairs (`O(min(n, m))` time, `O(min(n, m))` space)
