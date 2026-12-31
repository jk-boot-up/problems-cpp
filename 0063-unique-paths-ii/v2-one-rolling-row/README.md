# 63. Unique Paths II — v2: One rolling row

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-paths-ii/)

## Problem

A robot starts at the top-left of an `m × n` grid and moves only **right** or **down** to the bottom-right. Cells with `1` are
obstacles. Return the number of unique paths (it fits in 32 bits).

**Example**
```
[[0,0,0],
 [0,1,0],
 [0,0,0]] → 2
```

**Constraints**
* `1 <= m, n <= 100`

## Approach: One rolling row

> Paths into a cell = paths from above + paths from the left, and an obstacle cell has zero paths.

**Counting DP.** `dp[j]` is the number of ways into column `j` of the current row: `dp[j] = 0` on an obstacle, otherwise
`dp[j] += dp[j - 1]` (above is what is already in `dp[j]`, plus the left neighbour).

* Time: **O(m·n)** — each cell once.
* Space: **O(n)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/unique_paths_ii.hpp` | Solution |
| `tests/unique_paths_ii_test.cpp` | Tests |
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

* [v1-recursion](../v1-recursion/README.md): Recursion (`O(2^(m+n))` time, `O(m + n)` space)
