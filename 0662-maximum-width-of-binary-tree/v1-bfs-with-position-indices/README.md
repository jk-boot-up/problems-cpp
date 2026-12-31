# 662. Maximum Width of Binary Tree — v1: BFS with position indices

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-width-of-binary-tree/)

## Problem

The width of a level is the number of positions between its leftmost and rightmost non-null nodes, counting the null positions in between
as they would appear in a complete tree. Return the maximum width over all levels (it fits in 32 bits).

**Example**
```
[1,3,2,5,3,null,9]               → 4
[1,3,2,5,null,null,9,6,null,7]   → 7
```

**Constraints**
* `1 <= n <= 3000`

## Approach: BFS with position indices

> Number nodes like a heap (left = 2i, right = 2i + 1); a level's width is last index − first index + 1.

**Positions.** BFS with each node's position: children of `p` are `2p` and `2p + 1`. To avoid huge numbers, renumber each level relative to its
first position before expanding. Width = last − first + 1.

* Time: **O(n)** — each node once.
* Space: **O(w)** — the widest level.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_width.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/maximum_width_test.cpp` | Tests |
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

* [v2-first-position-of-each-level](../v2-first-position-of-each-level/README.md): First position of each level (`O(n)` time, `O(h)` space)
