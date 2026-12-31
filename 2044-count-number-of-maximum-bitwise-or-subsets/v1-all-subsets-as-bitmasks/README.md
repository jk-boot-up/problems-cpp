# 2044. Count Number of Maximum Bitwise-OR Subsets — v1: All subsets as bitmasks

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-number-of-maximum-bitwise-or-subsets/)

## Problem

The largest possible OR of a subset is the OR of all numbers. Return how many non-empty subsets reach it; subsets with different indices are different.

**Example**
```
[3,1]     → 2
[2,2,2]   → 7
[3,2,1,5] → 6
```

**Constraints**
* `1 <= nums.length <= 16`

## Approach: All subsets as bitmasks

> Compute the OR of each subset from a smaller one.

**Table.** Removing the lowest set bit of a mask gives a subset whose OR is already known; combine it with the number of this bit.

* Time: **O(2^n)** — constant work per subset.
* Space: **O(2^n)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_or_subsets.hpp` | Solution |
| `tests/maximum_or_subsets_test.cpp` | Tests |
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

* [v2-stop-when-the-maximum-is-reached](../v2-stop-when-the-maximum-is-reached/README.md): Stop when the maximum is reached (`O(2^n)` time, `O(n)` space)
