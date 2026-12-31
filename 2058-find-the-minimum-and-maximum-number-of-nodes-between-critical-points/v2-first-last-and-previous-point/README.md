# 2058. Find the Minimum and Maximum Number of Nodes Between Critical Points — v2: First, last and previous point

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-minimum-and-maximum-number-of-nodes-between-critical-points/)

## Problem

A node is critical if it has both neighbours and is strictly larger or strictly smaller than both. Return `[smallest, largest]` distance between two critical points, or `[-1, -1]` if there are fewer than two.

**Example**
```
[3,1]               → [-1,-1]
[5,3,1,2,5,1,2]     → [1,3]
[1,3,2,2,3,2,2,2,7] → [3,3]
```

**Constraints**
* `2 <= nodes <= 10^5`

## Approach: First, last and previous point

> The largest distance is between the first and last critical point, the smallest one between neighbours.

**One pass.** Walk with the previous value and a position counter. At each critical point, compare the distance to the previous one with the minimum; the maximum is the distance to the first one.

* Time: **O(n)** — one pass.
* Space: **O(1)**

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/critical_points.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `tests/critical_points_test.cpp` | Tests |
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

* [v1-collect-all-positions](../v1-collect-all-positions/README.md): Collect all positions (`O(n)` time, `O(n)` space)
