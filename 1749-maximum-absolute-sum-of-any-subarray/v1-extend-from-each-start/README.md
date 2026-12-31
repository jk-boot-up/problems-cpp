# 1749. Maximum Absolute Sum of Any Subarray — v1: Extend from each start

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/)

## Problem

Return the largest absolute value of the sum of any (possibly empty) subarray.

**Example**
```
[1,-3,2,3,-4]    → 5   ([2,3])
[2,-5,1,-4,3,-2] → 8   ([-5,1,-4])
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Extend from each start

> Compute the sums of all subarrays.

**Brute force.** The sum grows with each step to the right, so no inner summation is needed.

* Time: **O(n²)** — all pairs of borders.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_absolute_sum.hpp` | Solution |
| `tests/maximum_absolute_sum_test.cpp` | Tests |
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

* [v2-kadane-in-both-directions](../v2-kadane-in-both-directions/README.md): Kadane in both directions (`O(n)` time, `O(1)` space)
* [v3-highest-minus-lowest-prefix](../v3-highest-minus-lowest-prefix/README.md): Highest minus lowest prefix (`O(n)` time, `O(1)` space)
