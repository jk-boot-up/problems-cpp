# 967. Numbers With Same Consecutive Differences — v2: Append digit by digit

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/numbers-with-same-consecutive-differences/)

## Problem

Return all numbers with `n` digits in which neighbouring digits differ by exactly `k`. Leading zeros are not allowed; any order will do.

**Example**
```
n = 3, k = 7 → [181,292,707,818,929]
n = 2, k = 1 → [10,12,21,23,32,34,43,45,54,56,65,67,76,78,87,89,98]
```

**Constraints**
* `2 <= n <= 9`, `0 <= k <= 9`

## Approach: Append digit by digit

> From the last digit, only two next digits are possible.

**Depth-first search.** Start with each digit from 1 to 9 and append `last - k` and `last + k` if they are digits. For `k = 0` both are the same, so only one may be used.

* Time: **O(2^n)** — at most two choices per digit.
* Space: **O(2^n)** — the result; the recursion is only `n` deep.

## Project layout

| Path | Contents |
|------|----------|
| `src/same_differences.hpp` | Solution |
| `tests/same_differences_test.cpp` | Tests |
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

* [v1-level-by-level](../v1-level-by-level/README.md): Level by level (`O(2^n)` time, `O(2^n)` space)
