# 1922. Count Good Numbers — v2: Fast exponentiation

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-good-numbers/)

## Problem

A digit string is good if the digits at even indices are even (0, 2, 4, 6, 8) and those at odd indices are prime (2, 3, 5, 7). Return how many good strings of length `n` exist, modulo `10^9 + 7`.

**Example**
```
1  → 5
4  → 400
50 → 564908303
```

**Constraints**
* `1 <= n <= 10^15`

## Approach: Fast exponentiation

> Multiply 5 choices for even places and 4 for odd places, with powers by squaring.

**5^⌈n/2⌉ · 4^⌊n/2⌋.** The places are independent. Two neighbouring places have 20 choices, so compute `20^(n / 2)` and multiply by 5 for an odd length. Squaring the base while halving the exponent needs about 50 steps for the largest `n`.

* Time: **O(log n)** — one step per bit of the exponent.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/count_good_numbers.hpp` | Solution |
| `tests/count_good_numbers_test.cpp` | Tests |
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

* [v1-multiply-place-by-place](../v1-multiply-place-by-place/README.md): Multiply place by place (`O(n)` time, `O(1)` space)
