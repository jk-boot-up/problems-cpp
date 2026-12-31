# 416. Partition Equal Subset Sum — v2: 0/1 knapsack on sums

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partition-equal-subset-sum/)

## Problem

Return `true` if `nums` can be split into two subsets with equal sums.

**Example**
```
[1,5,11,5] → true ([1,5,5] and [11]),   [1,2,3,5] → false
```

**Constraints**
* `1 <= nums.length <= 200`; `1 <= nums[i] <= 100`

## Approach: 0/1 knapsack on sums

> Can some subset reach half of the total? A boolean knapsack over sums answers that.

**Subset sum.** If the total is odd, it is impossible. Otherwise `can[s]` says whether some subset sums to `s`; for each number `x`, update
`s` from `target` down to `x`: `can[s] |= can[s - x]` (going down uses each number once).

* Time: **O(n · S)** — S is half the total.
* Space: **O(S)** — one boolean array.

## Project layout

| Path | Contents |
|------|----------|
| `src/partition_equal_subset_sum.hpp` | Solution |
| `tests/partition_equal_subset_sum_test.cpp` | Tests |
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

* [v1-take-or-leave](../v1-take-or-leave/README.md): Take or leave (`O(2ⁿ)` time, `O(n)` space)
