# 221. Maximal Square — v2: DP on square sides

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximal-square/)

## Problem

Given an `m × n` binary matrix of `'0'` and `'1'`, return the **area** of the largest square containing only `'1'`s.

**Example**
```
1 0 1 0 0
1 0 1 1 1
1 1 1 1 1
1 0 0 1 0   → 4
```

**Constraints**
* `1 <= m, n <= 300`

## Approach: DP on square sides

> side[i][j] = 1 + min(top, left, top-left): a square is limited by its smallest neighbouring square.

**Side lengths.** `side[i][j]` is the largest all-ones square whose bottom-right corner is `(i, j)`. For a `'1'` it is
`1 + min(side[i-1][j], side[i][j-1], side[i-1][j-1])`; for a `'0'` it is 0. Track the maximum side and return its square.

* Time: **O(m·n)** — each cell once.
* Space: **O(m·n)** — the side table (one row would also do).

## Project layout

| Path | Contents |
|------|----------|
| `src/maximal_square.hpp` | Solution |
| `tests/maximal_square_test.cpp` | Tests |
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

* [v1-widths-from-the-right](../v1-widths-from-the-right/README.md): Widths from the right (`O(m² · n)` time, `O(m · n)` space)
