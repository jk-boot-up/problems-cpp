# 53. Maximum Subarray — v1: Brute force over all starts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Kadane's Algorithm &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-subarray/)

## Problem

Given an integer array `nums`, find the contiguous subarray (at least one element) with the largest sum, and return that sum.

**Example 1**
```
Input:  nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6   ([4,-1,2,1])
```

**Example 2**
```
Input:  nums = [-1]
Output: -1
```

**Constraints**
* `1 <= nums.length <= 10^5`; `-10^4 <= nums[i] <= 10^4`

## Approach: Brute force over all starts

> For each start, extend to every end, keeping a running sum.

**All subarrays.** For each start `i`, accumulate `sum` while extending `j` and keep the maximum.

* Time: **O(n²)** — about n²/2 subarrays.
* Space: **O(1)** — a running sum.

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_subarray.hpp` | Solution |
| `tests/maximum_subarray_test.cpp` | Tests |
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

* [v2-kadane-s-algorithm](../v2-kadane-s-algorithm/README.md): Kadane's algorithm (`O(n)` time, `O(1)` space)
