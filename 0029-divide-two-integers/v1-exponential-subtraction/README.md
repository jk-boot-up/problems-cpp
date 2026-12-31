# 29. Divide Two Integers — v1: Exponential subtraction

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/divide-two-integers/)

## Problem

Divide two integers **without** using multiplication, division or mod. The quotient truncates toward zero. If the result overflows 32 bits,
return `2^31 - 1`.

**Example**
```
10 / 3 = 3,   7 / -3 = -2,   -2147483648 / -1 = 2147483647
```

**Constraints**
* `-2^31 <= dividend, divisor <= 2^31 - 1`; `divisor != 0`

## Approach: Exponential subtraction

> Subtract the largest doubled divisor (divisor·2^k) that still fits, adding 2^k to the quotient each time.

**Doubling.** Work with negative numbers (they have the larger range). Repeatedly find the largest `divisor << k` that still fits in the
remaining dividend, subtract it and add `1 << k` to the quotient. Handle the single overflow case `MIN / -1` first.

* Time: **O(log² n)** — at most 31 outer rounds, each doubling up to 31 times.
* Space: **O(1)** — a few ints.

## Project layout

| Path | Contents |
|------|----------|
| `src/divide_two_integers.hpp` | Solution |
| `tests/divide_two_integers_test.cpp` | Tests |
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

* [v2-long-division-in-base-2](../v2-long-division-in-base-2/README.md): Long division in base 2 (`O(log n)` time, `O(1)` space)
