# 556. Next Greater Element III — v2: Next permutation of digits

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/next-greater-element-iii/)

## Problem

Return the smallest integer greater than `n` that uses exactly the same digits, or `-1` if none exists or it exceeds 32 bits.

**Example**
```
12 → 21,   21 → -1,   2147483486 → -1
```

**Constraints**
* `1 <= n <= 2^31 - 1`

## Approach: Next permutation of digits

> Apply next permutation to the digits; return -1 if there is none or it overflows 32 bits.

**Next permutation.** Find the rightmost digit smaller than its right neighbour, swap it with the smallest larger digit to its right,
reverse the tail. Parse as `long long` and check the 32-bit limit.

* Time: **O(d)** — d ≤ 10 digits.
* Space: **O(d)** — the digit array.

## Project layout

| Path | Contents |
|------|----------|
| `src/next_greater_element_iii.hpp` | Solution |
| `tests/next_greater_element_iii_test.cpp` | Tests |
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

* [v1-try-all-orders-of-the-digits](../v1-try-all-orders-of-the-digits/README.md): Try all orders of the digits (`O(d! · d)` time, `O(d)` space)
