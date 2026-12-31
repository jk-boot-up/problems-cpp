# 1526. Minimum Number of Increments on Subarrays to Form a Target Array — v1: Divide at the minimum

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-increments-on-subarrays-to-form-a-target-array/)

## Problem

Starting from zeros, one operation adds 1 to every element of a chosen subarray. Return the fewest operations that produce `target`.

**Example**
```
[1,2,3,2,1] → 3
[3,1,1,2]   → 4
[3,1,5,4,2] → 7
```

**Constraints**
* `1 <= target.length <= 10^5`, values up to `10^5`

## Approach: Divide at the minimum

> Raise the whole range to its smallest value, then solve the parts between the minima.

**Recursion.** A range needs `min - base` operations as a whole. The minimum splits it into two parts that start from this level. For sorted input, each split removes one element only.

* Time: **O(n²)** — a scan per split in the worst case.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/min_increments_on_subarrays.hpp` | Solution |
| `tests/min_increments_on_subarrays_test.cpp` | Tests |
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

* [v2-sum-of-all-rises](../v2-sum-of-all-rises/README.md): Sum of all rises (`O(n)` time, `O(1)` space)
