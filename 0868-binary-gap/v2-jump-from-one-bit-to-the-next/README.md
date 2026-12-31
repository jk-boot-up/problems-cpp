# 868. Binary Gap — v2: Jump from one bit to the next

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-gap/)

## Problem

Return the longest distance between two adjacent 1s in the binary form of `n`, or 0 if there are fewer than two. Only 0s may lie between adjacent 1s.

**Example**
```
22 (10110) → 2
8 (1000)   → 0
5 (101)    → 2
```

**Constraints**
* `1 <= n <= 10^9`

## Approach: Jump from one bit to the next

> Remove the lowest set bit again and again and compare neighbouring positions.

**Trailing zeros.** `n & (n - 1)` clears the lowest 1. After that, the number of trailing zeros is the position of the next one. The difference of two positions is their distance.

* Time: **O(log n)** — one step per set bit.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/binary_gap.hpp` | Solution |
| `tests/binary_gap_test.cpp` | Tests |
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

* [v1-check-every-bit](../v1-check-every-bit/README.md): Check every bit (`O(log n)` time, `O(1)` space)
