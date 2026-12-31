# 977. Squares of a Sorted Array — v1: Square and sort

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/squares-of-a-sorted-array/)

## Problem

Given a sorted array (which may contain negatives), return the squares of its values in sorted order, in O(n).

**Example**
```
[-4,-1,0,3,10] → [0,1,9,16,100],   [-7,-3,2,3,11] → [4,9,9,49,121]
```

**Constraints**
* `1 <= nums.length <= 10^4`

## Approach: Square and sort

> Compute all squares and sort them.

**Library sort.** It does not use that the input is sorted already.

* Time: **O(n log n)** — sorting.
* Space: **O(log n)** — stack of the sort, besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/squares_of_sorted_array.hpp` | Solution |
| `tests/squares_of_sorted_array_test.cpp` | Tests |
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

* [v2-two-pointers-from-both-ends](../v2-two-pointers-from-both-ends/README.md): Two pointers from both ends (`O(n)` time, `O(1)` space)
