# 324. Wiggle Sort II — v1: Sort and mix two halves

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/wiggle-sort-ii/)

## Problem

Reorder `nums` in place so that `nums[0] < nums[1] > nums[2] < nums[3] …`. A solution always exists.

**Example**
```
[1,5,1,1,6,4] → [1,6,1,5,1,4]
[1,3,2,2,3,1] → [2,3,1,3,1,2]
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`, `0 <= nums[i] <= 5000`

## Approach: Sort and mix two halves

> Sort a copy and take from the ends of the lower and the upper half in turn.

**Backwards from both halves.** The even places get the lower half, the odd places the upper half, each from its largest value down. Going backwards keeps equal values around the median apart.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/wiggle_sort_two.hpp` | Solution |
| `tests/wiggle_sort_two_test.cpp` | Tests |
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

* [v2-fill-from-the-largest-with-counters](../v2-fill-from-the-largest-with-counters/README.md): Fill from the largest with counters (`O(n + V)` time, `O(V)` space)
