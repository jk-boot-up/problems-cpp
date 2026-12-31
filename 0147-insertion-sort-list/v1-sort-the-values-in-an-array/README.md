# 147. Insertion Sort List — v1: Sort the values in an array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/insertion-sort-list/)

## Problem

Sort a linked list using insertion sort and return its head.

**Example**
```
4 → 2 → 1 → 3 becomes 1 → 2 → 3 → 4,   -1 → 5 → 3 → 4 → 0 becomes -1 → 0 → 3 → 4 → 5
```

**Constraints**
* `1 <= n <= 5000`

## Approach: Sort the values in an array

> Copy the values, sort them by insertion and write them back.

**Insertion sort with moves.** In an array, all larger values move one place to the right to make room. The list version avoids these moves and the copy.

* Time: **O(n²)** — up to `i` moves for the value at `i`.
* Space: **O(n)** — the values.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/insertion_sort_list.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `tests/insertion_sort_list_test.cpp` | Tests |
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

* [v2-splice-into-a-sorted-list](../v2-splice-into-a-sorted-list/README.md): Splice into a sorted list (`O(n²)` time, `O(1)` space)
