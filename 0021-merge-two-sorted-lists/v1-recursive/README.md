# 21. Merge Two Sorted Lists — v1: Recursive

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/merge-two-sorted-lists/)

## Problem

Merge two sorted linked lists `list1` and `list2` into one sorted list by splicing their nodes together. Return its head.

**Example 1**
```
Input:  list1 = 1 → 2 → 4, list2 = 1 → 3 → 4
Output: 1 → 1 → 2 → 3 → 4 → 4
```

**Example 2**
```
Input:  list1 = null, list2 = 0
Output: 0
```

**Constraints**
* `0..50` nodes per list; `-100 <= Node.val <= 100`; both sorted non-decreasing.

## Approach: Recursive

> The smaller head comes first; its next is the merge of everything that remains.

**Recursion.** If either list is empty, return the other. Otherwise the smaller head wins and its `next` becomes
`mergeTwoLists(winner->next, other)`.

* Time: **O(m + n)** — one call per node.
* Space: **O(m + n)** — the recursion depth.

Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.

## Project layout

| Path | Contents |
|------|----------|
| `src/merge_two_sorted_lists.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `tests/merge_two_sorted_lists_test.cpp` | Tests |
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

* [v2-iterative-with-dummy-head](../v2-iterative-with-dummy-head/README.md): Iterative with dummy head (`O(m + n)` time, `O(1)` space)
