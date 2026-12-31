# 1752. Check if Array Is Sorted and Rotated — v2: Count the drops

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/)

## Problem

Return `true` if `nums` is a non-decreasing array rotated by any number of positions (also zero).

**Example**
```
[3,4,5,1,2] → true
[2,1,3,4]   → false
[1,2,3]     → true
```

**Constraints**
* `1 <= nums.length <= 100`

## Approach: Count the drops

> A rotated sorted array, read as a circle, goes down at most once.

**One place to fall.** In a circle, a sorted array drops only between its largest and its smallest element. Count positions where an element is larger than the next one, including from the last to the first. More than one means it was not sorted.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/sorted_and_rotated.hpp` | Solution |
| `tests/sorted_and_rotated_test.cpp` | Tests |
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

* [v1-try-every-rotation](../v1-try-every-rotation/README.md): Try every rotation (`O(n²)` time, `O(1)` space)
