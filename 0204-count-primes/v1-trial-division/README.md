# 204. Count Primes — v1: Trial division

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-primes/)

## Problem

Return the number of prime numbers **strictly less than** `n`.

**Example**
```
10 → 4    (2, 3, 5, 7)
0  → 0
1  → 0
```

**Constraints**
* `0 <= n <= 5 * 10^6`

## Approach: Trial division

> Test each number for a divisor up to its square root.

**Trial division.** For each `x < n`, try divisors `2..√x`. Simple, but every number pays for its own test.

* Time: **O(n√n)** — up to `√x` divisions for each `x`.
* Space: **O(1)**.

## Project layout

| Path | Contents |
|------|----------|
| `src/count_primes.hpp` | Solution |
| `tests/count_primes_test.cpp` | Tests |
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

* [v2-sieve-of-eratosthenes](../v2-sieve-of-eratosthenes/README.md): Sieve of Eratosthenes (`O(n log log n)` time, `O(n)` space)
