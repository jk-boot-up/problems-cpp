# 3418. Maximum Amount of Money Robot Can Earn — v2: Three values per cell

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-amount-of-money-robot-can-earn/)

## Problem

A robot goes from the upper left to the lower right cell, only right or down. It collects positive values and loses negative ones to robbers. It may neutralize the robbers in at most 2 cells, which then cost nothing. Return the largest profit (it can be negative).

**Example**
```
[[0,1,-1],[1,-2,3],[2,-3,4]] → 8
[[10,10,10],[10,10,10]]      → 40
```

**Constraints**
* up to `500 × 500` cells

## Approach: Three values per cell

> Keep the best profit with zero, one or two robbers neutralized.

**DP with a counter.** `best[c][k]` is the largest profit at column `c` of the current row with at most `k` neutralized cells. Come from above or from the left with the same `k` and take the value; if it is negative, coming with `k - 1` and taking nothing is another choice. One row is enough.

* Time: **O(m · n)** — three values per cell.
* Space: **O(n)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/robot_money.hpp` | Solution |
| `tests/robot_money_test.cpp` | Tests |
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

* [v1-recursion-with-memory](../v1-recursion-with-memory/README.md): Recursion with memory (`O(m · n)` time, `O(m · n)` space)
