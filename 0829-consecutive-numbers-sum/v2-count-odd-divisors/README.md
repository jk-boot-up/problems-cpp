# 829. Consecutive Numbers Sum — v2: Count odd divisors

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/consecutive-numbers-sum/)

## Problem

Return in how many ways `n` can be written as a sum of consecutive positive integers (a single number counts as well).

**Example**
```
5  → 2   (5, 2 + 3)
9  → 3   (9, 4 + 5, 2 + 3 + 4)
15 → 4
```

**Constraints**
* `1 <= n <= 10^9`

## Approach: Count odd divisors

> Each odd divisor of n belongs to exactly one way of writing n as a sum of consecutive numbers.

**Odd divisors.** A sum of `k` numbers with the first `a` is `k(2a + k - 1) / 2`. The factors `k` and `2a + k - 1` of `2n` have different parity, and every odd divisor of `n` leads to exactly one such pair. The number of odd divisors is the product of `exponent + 1` over the odd prime factors.

* Time: **O(√n)** — trial division.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/consecutive_numbers_sum.hpp` | Solution |
| `tests/consecutive_numbers_sum_test.cpp` | Tests |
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

* [v1-try-every-length](../v1-try-every-length/README.md): Try every length (`O(√n)` time, `O(1)` space)
