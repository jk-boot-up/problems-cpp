# 82. Remove Duplicates from Sorted List II — v1: Count first

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/)

## Problem

Given the head of a **sorted** linked list, delete every node whose value appears more than once, leaving only values that were
distinct in the original list. Return the sorted result.

**Example 1**
```
Input:  1 → 2 → 3 → 3 → 4 → 4 → 5
Output: 1 → 2 → 5
```

**Example 2**
```
Input:  1 → 1 → 1 → 2 → 3
Output: 2 → 3
```

**Constraints**
* `0 <= n <= 300`; sorted ascending.

## Approach: Count first

> Count each value, then build a list of those that occur once.

**Two passes with a map.** The first pass counts, the second keeps only nodes with count 1. The sorted order is not needed.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the counters.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

Nodes are plain pointers, as on LeetCode. They are not freed, to keep the code about the algorithm.

## Project layout

| Path | Contents |
|------|----------|
| `src/remove_duplicates_list_ii.hpp` | Solution |
| `src/list_node.hpp` | Linked list node |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/remove_duplicates_list_ii_test.cpp` | Tests |
| `tests/my_hash_map_test.cpp` | Tests of the hash table |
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
  engine (use the 🔊 *Narration* button to turn the voice on or off; a female voice, Samantha when installed, is preferred). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v2-skip-whole-runs](../v2-skip-whole-runs/README.md): Skip whole runs (`O(n)` time, `O(1)` space)
