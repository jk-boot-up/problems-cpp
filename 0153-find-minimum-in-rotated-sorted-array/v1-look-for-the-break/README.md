# 153. Find Minimum in Rotated Sorted Array — v1: Look for the break

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)

## Problem

A sorted array of **unique** values was rotated between 1 and n times. Return its minimum element in O(log n).

**Example**
```
[3,4,5,1,2] → 1,  [4,5,6,7,0,1,2] → 0,  [11,13,15,17] → 11
```

**Constraints**
* `1 <= n <= 5000`; values are unique.

## Approach: Look for the break

> Go right until a number is smaller than the one before.

**Linear search.** In a rotated sorted array, there is at most one falling place, and the minimum stands directly behind it. Without such a place, the first number is the minimum.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/find_minimum_rotated.hpp` | Solution |
| `tests/find_minimum_rotated_test.cpp` | Tests |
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

* [v2-binary-search-against-the-right-end](../v2-binary-search-against-the-right-end/README.md): Binary search against the right end (`O(log n)` time, `O(1)` space)
