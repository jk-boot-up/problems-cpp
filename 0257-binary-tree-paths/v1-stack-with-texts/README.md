# 257. Binary Tree Paths — v1: Stack with texts

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-paths/)

## Problem

Return all root-to-leaf paths of a binary tree, in any order, written as `"a->b->c"`.

**Example**
```
[1,2,3,null,5] → ["1->2->5","1->3"]
[1]            → ["1"]
```

**Constraints**
* `1 <= n <= 100`

## Approach: Stack with texts

> Keep each waiting node together with the text of its path.

**Iterative.** A stack holds nodes, a second one the text up to each node. The right child is pushed first, so that the left side is finished first. Each entry carries its whole text.

* Time: **O(n · h)** — one text of length up to `h` per node.
* Space: **O(n · h)** — the texts on the stack.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/binary_tree_paths.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/binary_tree_paths_test.cpp` | Tests |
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

* [v2-dfs-carrying-the-path](../v2-dfs-carrying-the-path/README.md): DFS carrying the path (`O(n · h)` time, `O(h)` space)
