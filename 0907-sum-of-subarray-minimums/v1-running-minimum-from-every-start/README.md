# 907. Sum of Subarray Minimums — v1: Running minimum from every start

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-subarray-minimums/)

## Problem

Return the sum of `min(b)` over every contiguous subarray `b` of `arr`, modulo `10^9 + 7`.

**Example**
```
[3,1,2,4]        → 17   (3+1+2+4 + 1+1+2 + 1+1 + 1)
[11,81,94,43,3]  → 444
```

**Constraints**
* `1 <= arr.length, arr[i] <= 3 * 10^4`

## Approach: Running minimum from every start

> Extend each start to the right, keeping the minimum so far and adding it each time.

**Brute force.** For a fixed start, the minimum of the subarray ending at `j` is the smaller of the previous minimum and `arr[j]`.

* Time: **O(n²)** — every subarray once.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/sum_subarray_mins.hpp` | Solution |
| `tests/sum_subarray_mins_test.cpp` | Tests |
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

* [v2-monotonic-stack-of-contributions](../v2-monotonic-stack-of-contributions/README.md): Monotonic stack of contributions (`O(n)` time, `O(n)` space)
