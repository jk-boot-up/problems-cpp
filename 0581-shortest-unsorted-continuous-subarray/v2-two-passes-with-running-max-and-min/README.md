# 581. Shortest Unsorted Continuous Subarray — v2: Two passes with running max and min

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-unsorted-continuous-subarray/)

## Problem

Find the shortest contiguous subarray that, if sorted, makes the whole array sorted ascending. Return its length.

**Example**
```
[2,6,4,8,10,9,15] → 5   (sort [6,4,8,10,9])
[1,2,3,4]         → 0
[1]               → 0
```

**Constraints**
* `1 <= nums.length <= 10^4`

## Approach: Two passes with running max and min

> The right end is the last element smaller than the maximum before it; the left end is the first element bigger than the minimum after it.

**Running extremes.** Left to right, track the maximum so far: any element smaller than it is out of place, so the last such index is the
right end. Right to left, track the minimum so far: the last index (going left) bigger than it is the left end.

* Time: **O(n)** — two passes.
* Space: **O(1)**.

## Project layout

| Path | Contents |
|------|----------|
| `src/shortest_unsorted_subarray.hpp` | Solution |
| `tests/shortest_unsorted_subarray_test.cpp` | Tests |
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

* [v1-compare-with-a-sorted-copy](../v1-compare-with-a-sorted-copy/README.md): Compare with a sorted copy (`O(n log n)` time, `O(n)` space)
