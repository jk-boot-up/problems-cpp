# 1413. Minimum Value to Get Positive Step by Step Sum — v2: Lowest prefix sum

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-value-to-get-positive-step-by-step-sum/)

## Problem

Starting from a positive `startValue`, add the numbers of `nums` one after another. Return the smallest start value for which the sum is never below 1.

**Example**
```
[-3,2,-3,4,2] → 5
[1,2]         → 1
[1,-2,-3]     → 5
```

**Constraints**
* `1 <= nums.length <= 100`

## Approach: Lowest prefix sum

> The start value only has to lift the lowest running sum up to 1.

**The deepest point decides.** Compute the running sum from 0 and its minimum `low` (including the 0 at the start). The start value must satisfy `start + low >= 1`, so it is `1 - low`.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/minimum_start_value.hpp` | Solution |
| `tests/minimum_start_value_test.cpp` | Tests |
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

* [v1-try-start-values](../v1-try-start-values/README.md): Try start values (`O(n · V)` time, `O(1)` space)
