# 968. Binary Tree Cameras — v2: Greedy from the leaves

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-cameras/)

## Problem

A camera on a node monitors that node, its parent and its children. Return the minimum number of cameras that monitor the whole tree.

**Example**
```
[0,0,null,0,0]                  → 1
[0,0,null,0,null,0,null,null,0] → 2
```

**Constraints**
* `1 <= number of nodes <= 1000`, every value is 0

## Approach: Greedy from the leaves

> Never put a camera on a leaf: its parent sees more. Work bottom-up and place a camera only when a child is uncovered.

**Three states.** In post-order each node reports: *uncovered*, *has a camera* or *covered*. If a child is uncovered, this node must take a camera. Otherwise, if
a child has a camera, this node is covered. Otherwise it stays uncovered and leaves the job to its parent. An uncovered root needs one more
camera. A missing child counts as covered.

* Time: **O(n)** — each node once.
* Space: **O(h)** — recursion depth.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/binary_tree_cameras.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/binary_tree_cameras_test.cpp` | Tests |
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

* [v1-tree-dp-with-three-costs](../v1-tree-dp-with-three-costs/README.md): Tree DP with three costs (`O(n)` time, `O(h)` space)
