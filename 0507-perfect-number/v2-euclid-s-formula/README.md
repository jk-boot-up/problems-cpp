# 507. Perfect Number — v2: Euclid's formula

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/perfect-number/)

## Problem

Return whether `num` equals the sum of its positive divisors without the number itself.

**Example**
```
28 → true   (1 + 2 + 4 + 7 + 14)
7  → false
```

**Constraints**
* `1 <= num <= 10^8`

## Approach: Euclid's formula

> Every even perfect number has the form 2^(p-1) · (2^p - 1) with a prime 2^p - 1.

**Known form.** Euclid and Euler proved that the even perfect numbers are exactly those of this form; no odd one exists below 10^1500. For the primes 2, 3, 5, 7 and 13, `2^p - 1` is prime, and larger exponents exceed the limit.

* Time: **O(log num)** — one test per exponent.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/perfect_number.hpp` | Solution |
| `tests/perfect_number_test.cpp` | Tests |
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

* [v1-add-up-divisor-pairs](../v1-add-up-divisor-pairs/README.md): Add up divisor pairs (`O(√num)` time, `O(1)` space)
