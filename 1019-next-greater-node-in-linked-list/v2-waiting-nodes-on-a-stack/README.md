# 1019. Next Greater Node In Linked List — v2: Waiting nodes on a stack

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/next-greater-node-in-linked-list/)

## Problem

For each node of a linked list, find the value of the first later node with a strictly larger value, or 0.

**Example**
```
[2,1,5]     → [5,5,0]
[2,7,4,3,5] → [7,0,5,5,0]
```

**Constraints**
* up to `10^4` nodes

## Approach: Waiting nodes on a stack

> Nodes without an answer wait on the stack; a larger value answers all smaller ones on top.

**Falling stack.** Copy the list into an array list for access by index. The waiting values on the stack fall from bottom to top. Each new value pops all smaller ones and becomes their answer, then it waits itself.

* Time: **O(n)** — each index is pushed and popped at most once.
* Space: **O(n)** — values and stack.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/next_larger_nodes.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `tests/next_larger_nodes_test.cpp` | Tests |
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

* [v1-search-ahead-from-each-node](../v1-search-ahead-from-each-node/README.md): Search ahead from each node (`O(n²)` time, `O(1)` space)
