# 198. House Robber — v2: Two rolling variables

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/house-robber/)

## Problem

Houses along a street hold `nums[i]` money. You cannot rob two **adjacent** houses. Return the maximum amount you can rob.

**Example**
```
[1,2,3,1] → 4 (1 + 3),   [2,7,9,3,1] → 12 (2 + 9 + 1)
```

**Constraints**
* `1 <= nums.length <= 100`; `0 <= nums[i] <= 400`

## Approach: Two rolling variables

> At each house: either rob it (plus the best up to two houses back) or skip it (keep the best up to the previous house).

**DP.** `best(i) = max(best(i-1), best(i-2) + nums[i])`. Keep only `prev2` and `prev1`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two variables.

## Project layout

| Path | Contents |
|------|----------|
| `src/house_robber.hpp` | Solution |
| `tests/house_robber_test.cpp` | Tests |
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

* [v1-dp-table](../v1-dp-table/README.md): DP table (`O(n)` time, `O(n)` space)
