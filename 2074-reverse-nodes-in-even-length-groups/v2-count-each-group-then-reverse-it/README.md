# 2074. Reverse Nodes in Even Length Groups — v2: Count each group, then reverse it

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-nodes-in-even-length-groups/)

## Problem

The nodes are divided into groups of 1, 2, 3, … nodes; the last group may be incomplete. Reverse every group whose real length is even and return the head.

**Example**
```
[5,2,6,3,9,1,7,3,8,4] → [5,6,2,3,9,1,4,8,3,7]
[1,1,0,6]             → [1,0,1,6]
[1,1,0,6,5]           → [1,0,1,5,6]
```

**Constraints**
* up to `10^5` nodes

## Approach: Count each group, then reverse it

> Measure the real length of a group first; the last one may be shorter than planned.

**Two steps per group.** From the last node of the previous group, count up to `size` nodes. If the count is odd, walk over them. If it is even, move each node of the group behind the previous group's end, one by one, which reverses the group in place.

* Time: **O(n)** — each node is counted once and moved once.
* Space: **O(1)**

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/reverse_even_length_groups.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `tests/reverse_even_length_groups_test.cpp` | Tests |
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

* [v1-swap-values-in-an-array](../v1-swap-values-in-an-array/README.md): Swap values in an array (`O(n)` time, `O(n)` space)
