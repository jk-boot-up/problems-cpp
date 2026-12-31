# 987. Vertical Order Traversal of a Binary Tree — v2: DFS coordinates, then sort

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/)

## Problem

The root is at `(row 0, col 0)`; children are at `(row + 1, col - 1)` and `(row + 1, col + 1)`. Return the values column by column from left to right, each column from top
to bottom; nodes in the same place are ordered by value.

**Example**
```
[3,9,20,null,null,15,7] → [[9],[3,15],[20],[7]]
[1,2,3,4,5,6,7]         → [[4],[2],[1,5,6],[3],[7]]
```

**Constraints**
* `1 <= number of nodes <= 1000`

## Approach: DFS coordinates, then sort

> Give every node a column, row and value, sort by those three, and cut the list where the column changes.

**Sort by position.** A depth-first walk records `(col, row, val)` for every node. Sorting by these three keys gives exactly the requested order; start a new list whenever the
column changes.

* Time: **O(n log n)** — sorting all nodes.
* Space: **O(n)** — the records.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/vertical_traversal.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/vertical_traversal_test.cpp` | Tests |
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

* [v1-nested-sorted-maps](../v1-nested-sorted-maps/README.md): Nested sorted maps (`O(n log n)` time, `O(n)` space)
