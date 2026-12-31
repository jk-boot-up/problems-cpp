# 967. Numbers With Same Consecutive Differences — v1: Level by level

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

## Approach: Level by level

> Extend all numbers of one length to the next length.

**Breadth-first.** The list starts with 1 to 9. In every round, each number is replaced by its extensions. No recursion is needed, and the order stays ascending.

* Time: **O(2^n)** — the lists at most double.
* Space: **O(2^n)** — the current list.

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

* [v2-append-digit-by-digit](../v2-append-digit-by-digit/README.md): Append digit by digit (`O(2^n)` time, `O(2^n)` space)
