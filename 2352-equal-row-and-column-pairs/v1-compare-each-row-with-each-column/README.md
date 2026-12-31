# 2352. Equal Row and Column Pairs — v1: Compare each row with each column

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/equal-row-and-column-pairs/)

## Problem

Given an `n × n` grid, return the number of pairs `(r, c)` such that row `r` and column `c` contain the same values in the same order.

**Example**
```
[[3,2,1],[1,7,6],[2,7,7]]                 → 1
[[3,1,2,2],[1,4,4,5],[2,4,2,2],[2,4,2,2]] → 3
```

**Constraints**
* `1 <= n <= 200`

## Approach: Compare each row with each column

> Go through all pairs and stop at the first difference.

**Brute force.** Most pairs differ at the first number already, so this is faster in practice than the bound suggests.

* Time: **O(n³)** — `n²` pairs with up to `n` comparisons.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/equal_row_column_pairs.hpp` | Solution |
| `tests/equal_row_column_pairs_test.cpp` | Tests |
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

* [v2-hash-rows-look-up-columns](../v2-hash-rows-look-up-columns/README.md): Hash rows, look up columns (`O(n²)` time, `O(n²)` space)
