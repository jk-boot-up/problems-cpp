# 496. Next Greater Element I — v2: Monotonic stack + hash map

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/next-greater-element-i/)

## Problem

`nums1` is a subset of `nums2` (all values distinct). For each `x` in `nums1`, find the first value to the right of `x` in `nums2` that is
greater than `x`, or `-1`.

**Example**
```
nums1 = [4,1,2], nums2 = [1,3,4,2] → [-1,3,-1]
nums1 = [2,4],   nums2 = [1,2,3,4] → [3,-1]
```

**Constraints**
* `1 <= nums1.length <= nums2.length <= 1000`

## Approach: Monotonic stack + hash map

> A decreasing stack over nums2 finds every element's next greater value; a hash map answers the queries from nums1.

**One stack pass.** Scan `nums2`; while the current value is larger than the stack top, the top's next greater value is the current one:
record it in a `MyHashMap`. Then answer `nums1` from the map (default -1).

* Time: **O(m + n)** — each value is pushed and popped once.
* Space: **O(n)** — the stack and map.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `std::unordered_map`.

## Project layout

| Path | Contents |
|------|----------|
| `src/next_greater_element_i.hpp` | Solution |
| `src/my_hash_map.hpp` | Hash map written from scratch |
| `src/my_hash_set.hpp` | Hash set on top of it |
| `tests/next_greater_element_i_test.cpp` | Tests |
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

* [v1-search-and-look-right](../v1-search-and-look-right/README.md): Search and look right (`O(m · n)` time, `O(1)` space)
