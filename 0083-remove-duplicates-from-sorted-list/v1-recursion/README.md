# 83. Remove Duplicates from Sorted List — v1: Recursion

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-duplicates-from-sorted-list/)

## Problem

Given the head of a sorted linked list, delete duplicates so that each value appears once.

**Example**
```
[1,1,2]     → [1,2]
[1,1,2,3,3] → [1,2,3]
```

**Constraints**
* up to 300 nodes

## Approach: Recursion

> Clean the rest of the list first, then drop the head if it repeats.

**Trust the rest.** After the recursive call, the list behind the head has no duplicates. If its first value equals the head's, the head is not needed.

* Time: **O(n)** — one call per node.
* Space: **O(n)** — recursion depth.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/deduplicate_sorted_list.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `tests/deduplicate_sorted_list_test.cpp` | Tests |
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

* [v2-skip-equal-neighbours](../v2-skip-equal-neighbours/README.md): Skip equal neighbours (`O(n)` time, `O(1)` space)
