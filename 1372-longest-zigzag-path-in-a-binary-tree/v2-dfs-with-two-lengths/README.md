# 1372. Longest ZigZag Path in a Binary Tree — v2: DFS with two lengths

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-zigzag-path-in-a-binary-tree/)

## Problem

A zigzag path alternates between left and right child moves. Its length is the number of edges. Return the longest zigzag path in the tree.

**Example**
```
[1,null,1,1,1,null,null,1,1,null,1,null,null,null,1] → 3
[1,1,1,null,1,null,null,1,1,null,1]                  → 4
```

**Constraints**
* `1 <= n <= 5 * 10^4`

## Approach: DFS with two lengths

> Each node knows the zigzag length arriving from the left and from the right; turning extends, going straight restarts.

**Carry both directions.** `dfs(node, leftLen, rightLen)`: `leftLen` is the zigzag length if the last move was to the left (so the next
must go right). Going left continues `rightLen + 1` and resets the other to 0; going right continues `leftLen + 1`.

* Time: **O(n)** — each node once.
* Space: **O(h)** — the recursion stack.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/longest_zig_zag.hpp` | Solution |
| `src/tree_node.hpp` | Binary tree node |
| `tests/longest_zig_zag_test.cpp` | Tests |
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

* [v1-walk-from-every-node](../v1-walk-from-every-node/README.md): Walk from every node (`O(n · h)` time, `O(h)` space)
