# 643. Maximum Average Subarray I — v1: Sum each window again

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-average-subarray-i/)

## Problem

Find the contiguous subarray of length `k` with the maximum average and return that average.

**Example**
```
nums = [1,12,-5,-6,50,3], k = 4 → 12.75
```

**Constraints**
* `1 <= k <= n <= 10^5`

## Approach: Sum each window again

> Add k numbers for every start.

**Brute force.** Neighbouring windows share `k - 1` numbers, but all of them are added again. Dividing once at the end is enough, because the largest sum has the largest average.

* Time: **O(n · k)** — `k` additions per window.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_average_subarray.hpp` | Solution |
| `tests/maximum_average_subarray_test.cpp` | Tests |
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

* [v2-fixed-sliding-window](../v2-fixed-sliding-window/README.md): Fixed sliding window (`O(n)` time, `O(1)` space)
