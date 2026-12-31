# 233. Number of Digit One — v1: Look at every number

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-digit-one/)

## Problem

Return how often the digit 1 occurs in all numbers from 0 to `n`.

**Example**
```
13 → 6   (1, 10, 11 twice, 12, 13)
0  → 0
```

**Constraints**
* `0 <= n <= 10^9`

## Approach: Look at every number

> Count the ones in each number up to n.

**Brute force.** Split every number into its digits. For `10^9` this takes far too long.

* Time: **O(n log n)** — all digits of all numbers.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/number_of_digit_one.hpp` | Solution |
| `tests/number_of_digit_one_test.cpp` | Tests |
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

* [v2-count-per-decimal-position](../v2-count-per-decimal-position/README.md): Count per decimal position (`O(log n)` time, `O(1)` space)
