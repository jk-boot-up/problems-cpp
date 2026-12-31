# 992. Subarrays with K Different Integers — v1: Extend every start

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subarrays-with-k-different-integers/)

## Problem

Return the number of contiguous subarrays of `nums` that contain **exactly** `k` different integers.

**Example**
```
[1,2,1,2,3], k = 2 → 7
[1,2,1,3,4], k = 3 → 3
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`, `1 <= nums[i], k <= nums.length`

## Approach: Extend every start

> From each start, extend to the right and count while the number of distinct values equals k.

**Brute force.** For each start, keep a set of seen values while moving the end. Count when it holds exactly `k` values and stop once it holds more.

* Time: **O(n²)** — every start and end.
* Space: **O(n)** — the seen marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/subarrays_k_distinct.hpp` | Solution |
| `tests/subarrays_k_distinct_test.cpp` | Tests |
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

* [v2-at-most-k-minus-at-most-k-1](../v2-at-most-k-minus-at-most-k-1/README.md): At most k minus at most k − 1 (`O(n)` time, `O(n)` space)
