# 869. Reordered Power of 2 — v1: Try all orders

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reordered-power-of-2/)

## Problem

Return whether the digits of `n` can be reordered, without a leading zero, to a power of two.

**Example**
```
n = 1  → true
n = 10 → false
```

**Constraints**
* `1 <= n <= 10^9`

## Approach: Try all orders

> Build each permutation of the digits and test it.

**Backtracking.** Choose an unused digit for each place, but no zero at the beginning. A number is a power of two if only one bit is set.

* Time: **O(d! · d)** — `d` is the number of digits, at most ten.
* Space: **O(d)** — recursion depth and marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/reordered_power_of_two.hpp` | Solution |
| `tests/reordered_power_of_two_test.cpp` | Tests |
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

* [v2-compare-digit-counts](../v2-compare-digit-counts/README.md): Compare digit counts (`O(log² n)` time, `O(1)` space)
