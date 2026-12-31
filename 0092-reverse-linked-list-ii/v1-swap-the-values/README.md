# 92. Reverse Linked List II — v1: Swap the values

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-linked-list-ii/)

## Problem

Given the `head` of a singly linked list and positions `left <= right` (1-based), reverse the nodes from position `left` to
`right` and return the list.

**Example 1**
```
Input:  head = 1 → 2 → 3 → 4 → 5, left = 2, right = 4
Output: 1 → 4 → 3 → 2 → 5
```

**Example 2**
```
Input:  head = 5, left = 1, right = 1
Output: 5
```

**Constraints**
* `1 <= n <= 500`; `1 <= left <= right <= n`

**Follow-up:** one pass.

## Approach: Swap the values

> Store the nodes in an array and exchange the values between both positions.

**Two pointers on an array.** With all nodes in a list, start at `left` and `right` and swap values towards the middle. The links stay unchanged. This is simple, but it changes the contents of nodes, which is not always allowed.

* Time: **O(n)** — one pass and at most `n / 2` swaps.
* Space: **O(n)** — the list of nodes.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/reverse_linked_list_ii.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `tests/reverse_linked_list_ii_test.cpp` | Tests |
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

* [v2-one-pass-head-insertion](../v2-one-pass-head-insertion/README.md): One pass, head insertion (`O(n)` time, `O(1)` space)
