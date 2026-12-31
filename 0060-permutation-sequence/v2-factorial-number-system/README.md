# 60. Permutation Sequence — v2: Factorial number system

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/permutation-sequence/)

## Problem

The permutations of `1..n`, listed in lexicographic order, are numbered from 1. Return the `k`-th one as a string.

**Example**
```
n = 3, k = 3 → "213",   n = 4, k = 9 → "2314",   n = 3, k = 1 → "123"
```

**Constraints**
* `1 <= n <= 9`; `1 <= k <= n!`

## Approach: Factorial number system

> Factorials tell how many permutations start with each digit; pick digits one by one with k's factorial-base digits.

**Skip whole blocks.** With `m` digits left, each choice of first digit starts a block of `(m-1)!` permutations. Using zero-based `k`, the
block index is `k / (m-1)!`: take that remaining digit, set `k %= (m-1)!`, and repeat.

* Time: **O(n²)** — n picks, each removing from a list of up to n digits.
* Space: **O(n)** — the remaining digits.

## Project layout

| Path | Contents |
|------|----------|
| `src/permutation_sequence.hpp` | Solution |
| `tests/permutation_sequence_test.cpp` | Tests |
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

* [v1-step-from-one-order-to-the-next](../v1-step-from-one-order-to-the-next/README.md): Step from one order to the next (`O(n · k)` time, `O(n)` space)
