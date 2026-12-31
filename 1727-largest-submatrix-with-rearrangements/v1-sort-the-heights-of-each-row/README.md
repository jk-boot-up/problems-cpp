# 1727. Largest Submatrix With Rearrangements — v1: Sort the heights of each row

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-submatrix-with-rearrangements/)

## Problem

The columns of a binary matrix may be put into any order. Return the largest area of a rectangle that contains only ones.

**Example**
```
[[0,0,1],[1,1,1],[1,0,1]] → 4
[[1,0,1,0,1]]             → 3
[[1,1,0],[1,0,1]]         → 2
```

**Constraints**
* `1 <= m * n <= 10^5`

## Approach: Sort the heights of each row

> Compute the heights and sort them for every row.

**Greedy by height.** With the heights in falling order, the first `k` columns have at least the height of the `k`-th.

* Time: **O(m · n log n)** — sorting per row.
* Space: **O(n)** — heights and their sorted copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/largest_rearranged_submatrix.hpp` | Solution |
| `tests/largest_rearranged_submatrix_test.cpp` | Tests |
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

* [v2-keep-the-columns-ordered-by-height](../v2-keep-the-columns-ordered-by-height/README.md): Keep the columns ordered by height (`O(m · n)` time, `O(n)` space)
