# 525. Contiguous Array — v1: Test all parts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/contiguous-array/)

## Problem

Given a binary array, return the length of the longest contiguous subarray with an equal number of 0s and 1s.

**Example**
```
[0,1]                 → 2
[0,1,0]               → 2
[0,1,1,1,1,1,0,0,0]   → 6
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Test all parts

> Keep the balance of ones and zeros for each start.

**Brute force.** A one counts +1 and a zero counts -1. Whenever the balance is 0, the part contains equally many of both.

* Time: **O(n²)** — all pairs of start and end.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/contiguous_array.hpp` | Solution |
| `tests/contiguous_array_test.cpp` | Tests |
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

* [v2-earliest-index-of-each-balance](../v2-earliest-index-of-each-balance/README.md): Earliest index of each balance (`O(n)` time, `O(n)` space)
