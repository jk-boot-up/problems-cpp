# 328. Odd Even Linked List — v1: Collect in two passes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/odd-even-linked-list/)

## Problem

Group all nodes at **odd positions** (1st, 3rd, …) first, followed by nodes at even positions, keeping relative order within each group.
Use O(1) extra space and O(n) time.

**Example**
```
1 → 2 → 3 → 4 → 5        becomes 1 → 3 → 5 → 2 → 4
2 → 1 → 3 → 5 → 6 → 4 → 7 becomes 2 → 3 → 6 → 7 → 1 → 5 → 4
```

**Constraints**
* `0 <= n <= 10^4`

## Approach: Collect in two passes

> Put the nodes at odd positions into a list first, then those at even ones.

**New order in an array.** Store all nodes, take every second one from index 0, then every second one from index 1, and link them in this order.

* Time: **O(n)** — three passes.
* Space: **O(n)** — the list of nodes.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/odd_even_linked_list.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `tests/odd_even_linked_list_test.cpp` | Tests |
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

* [v2-two-interleaved-chains](../v2-two-interleaved-chains/README.md): Two interleaved chains (`O(n)` time, `O(1)` space)
