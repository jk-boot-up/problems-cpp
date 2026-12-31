# 1574. Shortest Subarray to be Removed to Make Array Sorted — v1: Binary search in the sorted end

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-subarray-to-be-removed-to-make-array-sorted/)

## Problem

Remove one subarray (possibly empty) so that the remaining elements never fall. Return its smallest length.

**Example**
```
[1,2,3,10,4,2,3,5] → 3   (remove [10,4,2])
[5,4,3,2,1]        → 4
[1,2,3]            → 0
```

**Constraints**
* `1 <= arr.length <= 10^5`

## Approach: Binary search in the sorted end

> For each element of the sorted beginning, search its partner.

**Independent searches.** The end is sorted, so the first value that is at least `arr[left]` can be found by binary search.

* Time: **O(n log n)** — one search per element of the beginning.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/shortest_subarray_to_remove.hpp` | Solution |
| `tests/shortest_subarray_to_remove_test.cpp` | Tests |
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

* [v2-join-a-prefix-and-a-suffix](../v2-join-a-prefix-and-a-suffix/README.md): Join a prefix and a suffix (`O(n)` time, `O(1)` space)
