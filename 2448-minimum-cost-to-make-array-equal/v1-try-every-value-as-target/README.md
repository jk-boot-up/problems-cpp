# 2448. Minimum Cost to Make Array Equal — v1: Try every value as target

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-make-array-equal/)

## Problem

Raising or lowering `nums[i]` by 1 costs `cost[i]`. Return the smallest total cost that makes all elements equal.

**Example**
```
nums = [1,3,5,2], cost = [2,3,1,14] → 8   (all become 2)
nums = [2,2,2,2,2], cost = [4,2,8,1,3] → 0
```

**Constraints**
* `1 <= n <= 10^5`, values up to `10^6`

## Approach: Try every value as target

> The best target is one of the values; compute the cost for each.

**Brute force.** Between two neighbouring values the cost changes linearly, so a minimum lies at one of the given values.

* Time: **O(n²)** — `n` targets, `n` terms each.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/min_cost_to_equalize.hpp` | Solution |
| `tests/min_cost_to_equalize_test.cpp` | Tests |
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

* [v2-binary-search-on-the-slope](../v2-binary-search-on-the-slope/README.md): Binary search on the slope (`O(n log V)` time, `O(1)` space)
* [v3-weighted-median](../v3-weighted-median/README.md): Weighted median (`O(n log n)` time, `O(n)` space)
