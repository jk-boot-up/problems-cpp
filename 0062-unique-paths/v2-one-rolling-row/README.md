# 62. Unique Paths — v2: One rolling row

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-paths/)

## Problem

A robot on an `m × n` grid starts at the top-left and moves only right or down. How many unique paths reach the bottom-right corner?

**Example**
```
m = 3, n = 7 → 28,   m = 3, n = 2 → 3
```

**Constraints**
* `1 <= m, n <= 100`; the answer fits in 32 bits.

## Approach: One rolling row

> Paths into a cell = paths from above + paths from the left.

**Row DP.** Start with a row of 1s (one way along the top edge). For each next row, `dp[j] += dp[j - 1]`.

* Time: **O(m·n)** — each cell once.
* Space: **O(n)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/unique_paths.hpp` | Solution |
| `tests/unique_paths_test.cpp` | Tests |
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

* [v1-combinatorics](../v1-combinatorics/README.md): Combinatorics (`O(min(m, n))` time, `O(1)` space)
