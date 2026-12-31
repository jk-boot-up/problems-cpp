# 1721. Swapping Nodes in a Linked List — v1: Nodes in an array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/swapping-nodes-in-a-linked-list/)

## Problem

Swap the **values** of the `k`-th node from the beginning and the `k`-th node from the end (1-indexed) and return the head.

**Example**
```
head = [1,2,3,4,5], k = 2 → [1,4,3,2,5]
head = [7,9,6,6,7,8,3,0,9,5], k = 5 → [7,9,6,6,8,7,3,0,9,5]
```

**Constraints**
* `1 <= k <= n <= 10^5`

## Approach: Nodes in an array

> Store all nodes, so that both can be reached by index.

**Direct access.** The node at `k` from the front has the index `k - 1`, the one from the end `n - k`.

* Time: **O(n)** — one walk.
* Space: **O(n)** — references to all nodes.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/swap_nodes_in_list.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `tests/swap_nodes_in_list_test.cpp` | Tests |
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

* [v2-two-pointers-swap-values](../v2-two-pointers-swap-values/README.md): Two pointers, swap values (`O(n)` time, `O(1)` space)
