# 781. Rabbits in Forest — v2: Groups of equal answers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rabbits-in-forest/)

## Problem

Each asked rabbit tells how many other rabbits have its colour. Given the `answers`, return the smallest possible number of rabbits in the forest.

**Example**
```
[1,1,2]    → 5
[10,10,10] → 11
```

**Constraints**
* `1 <= answers.length <= 1000`, `0 <= answers[i] < 1000`

## Approach: Groups of equal answers

> Rabbits that answer x come in colour groups of x + 1; count how many groups are needed.

**Fill a group before opening the next.** A rabbit answering `x` belongs to a colour with `x + 1` rabbits. Up to `x + 1` of them can give this answer. Keep the open places per answer: if one is free, use it; otherwise open a new group, adding `x + 1` rabbits and leaving `x` places.

* Time: **O(n)** — one pass.
* Space: **O(n)** — a counter per answer.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

## Project layout

| Path | Contents |
|------|----------|
| `src/rabbits_in_forest.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/rabbits_in_forest_test.cpp` | Tests |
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

* [v1-sort-and-cut-into-groups](../v1-sort-and-cut-into-groups/README.md): Sort and cut into groups (`O(n log n)` time, `O(1)` space)
