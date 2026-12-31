# 494. Target Sum — v3: Subset-count DP

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/target-sum/)

## Problem

Put `+` or `-` in front of every number of `nums` so the expression evaluates to `target`. Return the number of ways.

**Example**
```
nums = [1,1,1,1,1], target = 3 → 5
nums = [1], target = 1          → 1
```

**Constraints**
* `1 <= nums.length <= 20`; `0 <= nums[i] <= 1000`; `-1000 <= target <= 1000`

## Approach: Subset-count DP

> Choosing a plus-set P: sum(P) = (total + target) / 2, so count subsets with that sum.

**Reduce to subset counting.** With `P` the numbers given `+`: `sum(P) - (total - sum(P)) = target`, so `sum(P) = (total + target) / 2`.
If that is negative or not an integer, there are 0 ways. Otherwise `ways[s] += ways[s - x]` for each `x`, iterating `s` downward.

* Time: **O(n · S)** — S = (total + target) / 2.
* Space: **O(S)** — one array.

## Project layout

| Path | Contents |
|------|----------|
| `src/target_sum.hpp` | Solution |
| `tests/target_sum_test.cpp` | Tests |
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

* [v1-try-both-signs](../v1-try-both-signs/README.md): Try both signs (`O(2ⁿ)` time, `O(n)` space)
* [v2-map-of-reachable-sums](../v2-map-of-reachable-sums/README.md): Map of reachable sums (`O(n · S)` time, `O(S)` space)
