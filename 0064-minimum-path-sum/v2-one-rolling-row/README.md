# 64. Minimum Path Sum — v2: One rolling row

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-path-sum/)

## Problem

Given an `m × n` grid of non-negative numbers, find a path from the top-left to the bottom-right, moving only **right** or **down**,
that minimizes the sum of the numbers along it. Return that sum.

**Example**
```
[[1,3,1],
 [1,5,1],
 [4,2,1]]  → 7   (1 → 3 → 1 → 1 → 1)
```

**Constraints**
* `1 <= m, n <= 200`; `0 <= grid[i][j] <= 200`

## Approach: One rolling row

> Each cell's cheapest path comes from the cheaper of its top and left neighbours.

**Row DP.** `dp[j]` holds the best sum to the current row's column `j`. Going left to right, `dp[j] = grid[i][j] + min(dp[j] (from above),
dp[j-1] (from the left))`, with edge cells having only one choice.

* Time: **O(m·n)** — each cell once.
* Space: **O(n)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/minimum_path_sum.hpp` | Solution |
| `tests/minimum_path_sum_test.cpp` | Tests |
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

* [v1-full-dp-table](../v1-full-dp-table/README.md): Full DP table (`O(m·n)` time, `O(m·n)` space)
