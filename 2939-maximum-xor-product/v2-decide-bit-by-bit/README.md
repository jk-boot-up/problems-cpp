# 2939. Maximum Xor Product — v2: Decide bit by bit

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-xor-product/)

## Problem

Return the largest value of `(a XOR x) * (b XOR x)` for `0 <= x < 2^n`, modulo `10^9 + 7`.

**Example**
```
a = 12, b = 5, n = 4 → 98
a = 6, b = 7, n = 5  → 930
a = 1, b = 6, n = 3  → 12
```

**Constraints**
* `0 <= a, b < 2^50`, `0 <= n <= 50`

## Approach: Decide bit by bit

> Equal bits can both become 1; different bits go to the smaller number.

**Fixed sum, small difference.** Only the lowest `n` bits can be changed. Where both bits are equal, `x` can turn both into 1. Where they differ, exactly one number keeps a 1. The sum of the two results is then fixed, and the product is largest when they are as close as possible: from the highest bit down, give the 1 to the number that is smaller so far.

* Time: **O(n)** — one step per bit.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/maximum_xor_product.hpp` | Solution |
| `tests/maximum_xor_product_test.cpp` | Tests |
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

* [v1-try-every-x](../v1-try-every-x/README.md): Try every x (`O(2^n)` time, `O(1)` space)
