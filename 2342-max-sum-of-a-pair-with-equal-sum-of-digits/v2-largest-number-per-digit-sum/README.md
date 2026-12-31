# 2342. Max Sum of a Pair With Equal Sum of Digits — v2: Largest number per digit sum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-sum-of-a-pair-with-equal-sum-of-digits/)

## Problem

Return the largest `nums[i] + nums[j]` with `i != j` for two numbers with equal digit sums, or `-1`.

**Example**
```
[18,43,36,13,7] → 54   (18 + 36, digit sum 9)
[10,12,19,14]   → -1
```

**Constraints**
* up to `10^5` numbers up to `10^9`

## Approach: Largest number per digit sum

> For each digit sum, only the largest number so far is a useful partner.

**Small table.** Digit sums are at most 81 (`999999999`), so an array with 82 entries replaces a map. For each number, combine it with the stored one, then keep the larger of both.

* Time: **O(n · d)** — `d` is the number of digits, at most ten.
* Space: **O(1)** — 82 entries.

## Project layout

| Path | Contents |
|------|----------|
| `src/equal_digit_sum.hpp` | Solution |
| `tests/equal_digit_sum_test.cpp` | Tests |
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

* [v1-compare-all-pairs](../v1-compare-all-pairs/README.md): Compare all pairs (`O(n²)` time, `O(n)` space)
