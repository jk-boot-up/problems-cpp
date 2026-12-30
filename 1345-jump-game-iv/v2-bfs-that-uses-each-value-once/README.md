# 1345. Jump Game IV — v2: BFS that uses each value once

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/jump-game-iv/)

## Problem

From index `i` you may go to `i + 1`, `i - 1`, or any `j` with `arr[j] == arr[i]`. Return the smallest number of steps from the first to the last index.

**Example**
```
[100,-23,-23,404,100,23,23,23,3,404] → 3
[7]                                  → 0
[7,6,9,6,9,6,9,7]                    → 1
```

**Constraints**
* `1 <= arr.length <= 5 * 10^4`

## Approach: BFS that uses each value once

> When one index of a value is reached, all others are one step away; afterwards the group can be deleted.

**Clear used groups.** Equal values form a complete graph with up to n² edges. But a breadth-first search needs them only once: the first index of the group adds all the others, and then the group is removed from the map.

* Time: **O(n)** — each index is queued once, each group used once.
* Space: **O(n)** — groups, marks and queue.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

## Project layout

| Path | Contents |
|------|----------|
| `src/jump_to_equal_values.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/jump_to_equal_values_test.cpp` | Tests |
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

* [v1-scan-for-equal-values-each-time](../v1-scan-for-equal-values-each-time/README.md): Scan for equal values each time (`O(n²)` time, `O(n)` space)
